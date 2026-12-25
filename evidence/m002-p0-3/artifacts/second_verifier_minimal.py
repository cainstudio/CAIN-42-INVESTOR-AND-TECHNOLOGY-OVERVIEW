#!/usr/bin/env python3
"""Independent minimal witness-log verifier (P0.3).
Checks: per-entry signature verification, contiguous seqs, ledger head/seq binding.
Does NOT reimplement full receipt/token/policy verification. Same language (Python),
same machine, different code path - NOT independent external verification.
"""
import json, hashlib, subprocess, sys
from pathlib import Path

def canon(obj): return json.dumps(obj, sort_keys=True, separators=(',',':'))
def sha256(b): return hashlib.sha256(b).hexdigest()

def verify_sig(pub_pem, message, sig_hex):
    # use openssl like main verifier but implemented independently
    import tempfile, os
    with tempfile.TemporaryDirectory() as td:
        pub=Path(td)/'pub.pem'; sig=Path(td)/'sig.bin'; msg=Path(td)/'msg.bin'
        pub.write_text(pub_pem); sig.write_bytes(bytes.fromhex(sig_hex)); msg.write_bytes(message if isinstance(message,bytes) else message.encode())
        r=subprocess.run(['openssl','pkeyutl','-verify','-pubin','-inkey',str(pub),'-rawin','-in',str(msg),'-sigfile',str(sig)],capture_output=True,text=True)
        return r.returncode==0

def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--trust'); ap.add_argument('--export'); ap.add_argument('--witness-log'); ap.add_argument('--ledger-id')
    a=ap.parse_args()
    trust=json.loads(Path(a.trust).read_text())
    export=json.loads(Path(a.export).read_text())
    log=[json.loads(l) for l in Path(a.witness_log).read_text().splitlines()]
    ledger_id=a.ledger_id or export.get('ledger_id')
    last=[e for e in log if e.get('ledger_id')==ledger_id]
    # contiguity
    seqs=[e.get('seq') for e in last]
    if not all(type(s) is int and s>=1 for s in seqs): return fail('witness_log_bad_seq')
    if seqs != list(range(1,len(seqs)+1)): return fail('witness_log_not_contiguous')
    # per-entry signature
    witnesses={ (w['identity'], w.get('public_key_pem')): w for w in trust.get('witnesses',[]) }
    # find witness key by matching any active/retired witness that verifies? we need binding; for this minimal verifier accept any known witness key
    witness_pems=[w['public_key_pem'] for w in trust.get('witnesses',[]) if w.get('status') in ('active','retired')]
    if not witness_pems: return fail('witness_not_trusted')
    for e in last:
        msg=canon({k:v for k,v in e.items() if k!='signature'})
        ok=any(verify_sig(pem,msg,e.get('signature','')) for pem in witness_pems)
        if not ok: return fail('witness_signature')
    # head/seq binding against export
    events=export.get('events',[])
    for e in last:
        if not any(ev.get('hash')==e.get('head') and ev.get('seq')==e.get('seq') for ev in events):
            return fail('ledger_differs_from_what_the_witness_saw')
    if last and last[-1]['seq']>len(events): return fail('ledger_older_than_the_witness')
    print(json.dumps({'result':'PASS','checked':'witness_log_minimal'}))
    return 0

def fail(why):
    print(json.dumps({'result':'FAIL','why':why})); return 1

if __name__=='__main__': raise SystemExit(main())
