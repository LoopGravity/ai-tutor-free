# Durable steps from scratch: a journal makes a run resumable; an idempotency key at the target makes the side effect safe to repeat.
class Crash(Exception): pass

class Mailer:
    """The outside world. 'sent' counts real side effects; with dedupe it honours an idempotency key like Stripe's Idempotency-Key."""
    def __init__(self, dedupe): self.sent, self.seen, self.dedupe = 0, {}, dedupe
    def send(self, to, key):
        if self.dedupe and key in self.seen: return self.seen[key]
        self.sent += 1; self.seen[key] = f"msg-{self.sent}"; return self.seen[key]

def run(journal, mailer, crash_at=None, use_journal=True, use_key=True):
    """Steps: plan -> send -> record. crash_at='after_send' dies after the effect but before the journal entry."""
    steps = ["plan", "send_report", "write_summary"]
    for s in steps:
        if use_journal and s in journal: continue                             # already done: replay the recorded result, do not re-run
        if s == "send_report":
            r = mailer.send("ops@example.com", key="run-42/send_report" if use_key else object())
            if crash_at == "after_send": raise Crash("died after sending, before recording")
        else: r = f"{s}-ok"
        journal[s] = r                                                          # record AFTER the effect: a crash in between re-runs the effect
    return journal

def trial(label, use_journal, dedupe, use_key):
    journal, mailer = {}, Mailer(dedupe)
    try: run(journal, mailer, crash_at="after_send", use_journal=use_journal, use_key=use_key)
    except Crash: pass
    run(journal, mailer, use_journal=use_journal, use_key=use_key)            # the restart
    print(f"{label:44} emails sent = {mailer.sent}   journal = {sorted(journal)}")

trial("1. restart from scratch (no journal)", False, False, False)
trial("2. journal only (crash after effect)", True, False, False)
trial("3. journal + idempotency key at the target", True, True, True)
