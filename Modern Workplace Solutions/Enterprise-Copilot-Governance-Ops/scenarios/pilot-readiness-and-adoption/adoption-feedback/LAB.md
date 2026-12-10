# Pilot adoption and feedback report

A pilot lead wants to know whether people are trying the tool and what prevented useful outcomes. Keep adoption, user feedback and productivity as separate questions.

Use Python 3 with the supplied check.py. The synthetic cohort and event list represent one fixed reporting window. User aliases are invented. No tenant, API access, licence or real usage export is needed.

Run python3 check.py. Count distinct eligible users with a use event. Ignore repeat events, feedback-only records and users outside the cohort. Divide by the number eligible. Return unknown when the denominator is empty.

Check the four printed results against 1/2 (50%), 0/2, 0/1 and unknown. Add a use event for the other eligible person in the first fixture. Change its expected answer to 2/2 (100%) and rerun. Restore the starting values.

Add a separate feedback note such as “could not find the approved template”. Choose a training change, name an owner and agree a comparable follow-up task. Usage alone cannot show time saved, accuracy or satisfaction.

Handover: record cohort definition, window, exclusions, denominator and feedback theme. In a workplace agree privacy and retention with the data owner, suppress small groups and review the change with users. Remove local working copies.
