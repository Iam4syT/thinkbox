# Pilot content-access review

Before enabling a pilot group, a content owner needs to know which items have wider access than intended. This local exercise compares two explicit lists. It cannot discover effective permissions in SharePoint or predict a Copilot response.

Use Python 3 and a clean folder. Open check.py and inspect the four invented records. Owner is a label. Audience means effective readers supplied by the fixture. Allowed means the owner-approved readers. Never enter tenant IDs or real documents.

Run python3 check.py from the solution directory. For each record, check whether ownership and both lists are known. Compare actual readers to approved readers. A reader outside the approved list triggers hold. Missing evidence triggers review.

Read the output in order. Expect ready, hold, review and review. Change the second fixture to remove all-staff and change its expected answer to ready. Rerun and retain the before/after outputs, then restore the fixture.

Failure drill: leave the approved list unknown while retaining an owner. The result must be review. A real deployment would also need nested-group membership, sharing links, owner sign-off and a new access test before enabling the pilot.

Handover: present the held item without its content to an owner. Record decision, owner, date and retest. Delete the disposable working copy after saving the synthetic output. No permissions are changed.
