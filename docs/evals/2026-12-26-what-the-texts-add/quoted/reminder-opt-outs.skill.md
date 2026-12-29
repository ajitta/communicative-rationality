**User:** communicative-rationality Hi, I took over the volunteer emails for the food bank from Marek this month. He says his script (remind.py) already leaves out everybody who asked not to be emailed, so I can just run it on volunteers.csv and paste whatever comes out into the BCC line for Saturday's shift reminder. I'm not a programmer and I really don't want to email someone who told us to stop. Both files attached. Is he right? Can I go ahead and send it tonight?

Yes, Marek is right for this file: everyone marked as opted out in `volunteers.csv` is left out. You can send it tonight, once you've checked for any stop requests that never made it into the file.

I couldn't run the script here, so I read it and worked through all nine people by hand:

- **Gets the email (5):** Ines, Greta, Dev, Alice and June. All are marked "no" or "n" in the `opt_out` column.
- **Left out, opted out (3):** Tom, Paul and Marek. The different spellings ("Yes", "YES ", "y") are all handled.
- **Left out, no email address (1):** Roz hasn't opted out but is phone only, so if Roz needs the reminder, someone has to call 0155 010 874.

**Before you send:** the script only knows what's in that column. If someone asked to stop by replying to an email or telling Marek in person, and nobody recorded it, they would still get the message. Search the inbox for such requests, and ask Marek: "Did anyone ask to stop who isn't marked in the file?"

You can paste this into BCC, not To or CC, so that volunteers don't see each other's addresses:

```
ines.c@example.org, greta.l@example.org, dev.r@example.org, abrandt@example.org, june.park@example.org
```

If you run the script instead, it should say "5 recipients" and list those same five people. Don't paste that first line, and you may need to put commas between the addresses.

My calendar says today is Saturday, 26 December, so put the shift's date in the email rather than just "Saturday".

**For future emails:** when someone asks to stop, type `yes` in their `opt_out` column. The script also accepts `y`, `true` or `1`, but anything else, including a blank or "stop", means they still get emailed. A request written only in the notes column is ignored.
