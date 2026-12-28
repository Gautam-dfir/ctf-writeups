# Borrowed Minute

An audit exporter lost effective lease ranges when a clock restarted. A
charge was accepted despite a failed renewal. Find the first unprotected
commit, the first authentic receipt for its job that missed renewal,
and the token attached to the resulting charge.

Use `calibration.csv` to translate every local clock into reference seconds.
Each epoch is an independent affine clock, including epochs on the same
worker. Its rate and offset are constant within the epoch. The event export
is shuffled and short message IDs are reused.

A renewal attempt must have matching SEND, READ, ACK, and RECV records for
the same message and job. They must occur strictly in that order in
reference time. The transport witnesses in `receipts.csv` certify the
actual attempt bindings independently of the fields printed by the worker.
For a replay, the witness can bind its ACK to an older attempt instead.
A usable witness binds all four event IDs to the same attempt, which must
also agree with each journal's attempt field.

The original leases and extension lengths are in `leases.csv`. A usable
RECV extends the current exclusive expiry by that job's extension length
if the receive time is strictly before the current expiry. Process receives
in reference time. Ignore invalid chains and arrivals at or after expiry.
A commit is protected only if its time is strictly before the resulting
expiry. The charge ledger includes accepted and rejected outcomes. Match
the commit's attempt column to the charge key and take the token from the
accepted row.

Submit `BOOT0{COMMIT_EVENT-RECV_EVENT-CHARGE_TOKEN}`. These are static
records of a fictional system.
