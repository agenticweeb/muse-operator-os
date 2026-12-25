# Heartbeat reclaim
Lower heartbeat to 4h when user approves. Feed pulses run hourly as system cron; runtime manages feed-pulse-01 and rejects user updates. Report exact error. Count estimated units before/after. Never claim Feed lowered when system blocks change.
