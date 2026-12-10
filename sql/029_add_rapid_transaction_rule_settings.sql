ALTER TABLE banking.risk_rules
ADD COLUMN threshold_count INTEGER,
ADD COLUMN time_window_minutes INTEGER;

INSERT INTO banking.risk_rules (
	rule_name,
	rule_type,
	threshold_count,
	time_window_minutes,
	risk_score,
	is_active
)
VALUES (
	'Rapid Outgoing Transfers',
	'RAPID_TRANSACTION',
	5,
	2,
	60,
	TRUE
);

