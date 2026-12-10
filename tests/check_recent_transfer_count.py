from src.risk_engine import get_recent_outgoing_transfer_count

account_id = 1
time_window_minutes = 2

count = get_recent_outgoing_transfer_count(account_id, time_window_minutes)

print(f"Account {account_id} has {count} outgoing transfers in the last {time_window_minutes} minutes.")