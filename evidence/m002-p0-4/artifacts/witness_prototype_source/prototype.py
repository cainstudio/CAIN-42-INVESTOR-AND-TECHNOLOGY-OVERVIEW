#!/usr/bin/env python3
"""P0.4 isolated witness prototype (SIMULATED, same machine).
Demonstrates freshness anchor logic only. NOT off-host, NOT production.
"""
import json, hashlib, time
from pathlib import Path

def canon(o): return json.dumps(o, sort_keys=True, separators=(',',':'))
def h(o): return hashlib.sha256(canon(o).encode()).hexdigest()

class WitnessAuthority:
    """Simulated separate witness (same process here - NOT independent)."""
    def __init__(self):
        self.latest = {}  # (repo,campaign) -> checkpoint
        self.log = []
    def acknowledge(self, ck):
        key=(ck['repository'],ck['campaign_id'])
        prev=self.latest.get(key)
        if prev and ck['terminal_seq'] < prev['terminal_seq']:
            return {'ack':False,'reason':'stale_checkpoint'}
        if prev and ck['terminal_seq'] == prev['terminal_seq'] and ck['terminal_digest'] != prev['terminal_digest']:
            return {'ack':False,'reason':'conflicting_checkpoint'}
        if prev and ck['prev_checkpoint_digest'] != h(prev):
            return {'ack':False,'reason':'bad_prev_checkpoint_digest'}
        # accept
        rec={'ack':True,'checkpoint_digest':h(ck),'terminal_seq':ck['terminal_seq'],'witness_time':int(time.time())}
        self.latest[key]=ck; self.log.append({'ck':ck,'rec':rec})
        return rec
    def latest_for(self, repo, campaign):
        return self.latest.get((repo,campaign))

def verify_with_anchor(ck, anchor_latest):
    if anchor_latest is None:
        return {'result':'INDETERMINATE','reason':'missing_witness_acknowledgment'}
    if ck['terminal_seq'] < anchor_latest['terminal_seq']:
        return {'result':'FAIL','reason':'stale_checkpoint'}
    if ck['terminal_seq'] == anchor_latest['terminal_seq'] and h(ck) != h(anchor_latest):
        return {'result':'FAIL','reason':'conflicting_checkpoint'}
    if ck['terminal_seq'] > anchor_latest['terminal_seq']:
        return {'result':'INDETERMINATE','reason':'anchor_behind_presented_checkpoint'}
    return {'result':'PASS','reason':None}

def make_ck(repo,campaign,seq,digest,prev_digest=None):
    return {'schema':'cain42.checkpoint.v0.experimental','repository':repo,'campaign_id':campaign,'terminal_seq':seq,'terminal_digest':digest,'prev_checkpoint_digest':prev_digest}

def run():
    W=WitnessAuthority()
    repo, camp = 'cainstudio/cain-42-rsi-x','fixture-1'
    ck1=make_ck(repo,camp,1,'d1')
    ck2=make_ck(repo,camp,2,'d2',h(ck1))
    ck3=make_ck(repo,camp,3,'d3',h(ck2))
    out=[]
    # valid
    out.append(('ack_ck1', W.acknowledge(ck1)))
    out.append(('verify_ck1', verify_with_anchor(ck1, W.latest_for(repo,camp))))
    out.append(('ack_ck2', W.acknowledge(ck2)))
    out.append(('ack_ck3', W.acknowledge(ck3)))
    out.append(('verify_ck3', verify_with_anchor(ck3, W.latest_for(repo,camp))))
    # stale
    out.append(('ack_stale_ck2', W.acknowledge(ck2)))
    out.append(('verify_stale_ck2', verify_with_anchor(ck2, W.latest_for(repo,camp))))
    # conflicting same seq different digest
    ck3b=make_ck(repo,camp,3,'d3b',h(ck2))
    out.append(('ack_conflicting_ck3b', W.acknowledge(ck3b)))
    # missing ack / no anchor
    out.append(('verify_missing_anchor', verify_with_anchor(ck1, None)))
    # rollback attempt: present ck2 when anchor knows ck3
    out.append(('rollback_present_ck2_against_ck3_anchor', verify_with_anchor(ck2, W.latest_for(repo,camp))))
    # replay from other campaign
    out.append(('verify_other_campaign_missing_anchor', verify_with_anchor(ck1, W.latest_for(repo,'other'))))
    return out

if __name__=='__main__':
    res=run()
    print(json.dumps(res, indent=2))
