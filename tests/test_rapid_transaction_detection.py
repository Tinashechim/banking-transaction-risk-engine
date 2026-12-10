
from uuid import uuid4

from src.transfers import transfer_funds
from src.risk_engine import get_recent_outgoing_transfer_count


FROM_ACCOUNT_ID = 4
TO_ACCOUNT_ID = 1
TRANSFER_AMOUNT = 1
TIME_WINDOW_MINUTES = 2

test_reference = f"RAPID-TEST-{uuid4().hex[:12]}"


for transfer_number in range(1, 6):
    reference = f"{test_reference}-{transfer_number}"

    transfer_funds(
        FROM_ACCOUNT_ID,
        TO_ACCOUNT_ID,
        TRANSFER_AMOUNT,
        reference,
    )

    print(f"Transfer {transfer_number} completed: R{TRANSFER_AMOUNT:.2f}")


final_count = get_recent_outgoing_transfer_count(
    FROM_ACCOUNT_ID,
    TIME_WINDOW_MINUTES,
)

print(f"Outgoing transfers in the last 2 minutes: {final_count}")
