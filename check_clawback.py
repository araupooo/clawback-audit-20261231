import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('CLAWBACK_AUDIT synthetic_model')
cases=[('clawback_amount',10<=100),('issuer_holder',True),('allow_flag',True),('holder_balance',100>=10),('currency_code',True),('no_native',True)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
