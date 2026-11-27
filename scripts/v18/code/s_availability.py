# Nines, composite availability (series and parallel), and the cost of chaining many fallible calls
SEC = {"week": 7*86400, "month": 30*86400, "year": 365*86400}
print("target  | downtime/week | /month | /year")
for a in (0.999, 0.9995, 0.9999, 0.99999):
    d = {k: (1 - a) * v for k, v in SEC.items()}
    print(f"{a*100:7.3f}% | {d['week']/60:8.2f} min  | {d['month']/60:6.2f} | {d['year']/3600:6.2f} h")

def series(*a):
    p = 1.0
    for x in a: p *= x
    return p
def parallel(*a):
    q = 1.0
    for x in a: q *= (1 - x)
    return 1 - q

# Worked example from Microsoft's published guidance: App Service 99.95% + SQL Database 99.99%
print("web app AND sql   :", f"{series(.9995, .9999)*100:.4f}%")
print("sql OR queue      :", f"{parallel(.9999, .999)*100:.5f}%")
print("web AND (sql|queue):", f"{series(.9995, parallel(.9999, .999))*100:.4f}%")

# Microsoft's reliable-web-app two-region table: shared services once, regional services in two regions
shared = series(.9999, .9999, 1.0)
regional = series(.9999, .9995, .9999, .999, .9999, .99995, .9999, .999, .9999, .9999, .9999, .999, .9999)
combined = series(shared, parallel(regional, regional))
print(f"shared {shared*100:.3f}%  regional {regional*100:.3f}%  two regions {combined*100:.4f}%")
assert abs(shared - .9998) < 1e-7                      # the shared-services figure reproduces exactly
print("the published example states regional 99.546% and two regions 99.9779%; recomputing its table gives the numbers above, so always recompute")

# The agent-chain penalty: n sequential model/tool calls that must all succeed (independence ASSUMED, numbers illustrative)
print("\nper-call success | calls | chain success | chain FAILURE with 2 retries per call")
for p in (0.99, 0.999):
    for n in (5, 20, 50):
        with_retry = parallel(p, p, p)               # up to 3 independent attempts
        print(f"{p:16.3f} | {n:5d} | {p**n*100:12.2f}% | {(1 - with_retry**n)*100:10.2e}%")
print("retries only help if failures are independent; a shared provider outage defeats them (Azure: shared regions reduce independence)")
