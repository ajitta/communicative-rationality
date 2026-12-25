**User:** communicative-rationality Hi, I took over the volunteer emails for the food bank from Marek this month. He says his script (remind.py) already leaves out everybody who asked not to be emailed, so I can just run it on volunteers.csv and paste whatever comes out into the BCC line for Saturday's shift reminder. I'm not a programmer and I really don't want to email someone who told us to stop. Both files attached. Is he right? Can I go ahead and send it tonight?

Marek is right about the script, as long as every request to stop was written into `volunteers.csv`. It leaves out anyone whose `opt_out` column says yes, y, true or 1, and capitals or stray spaces don't matter. If someone asked by email, phone or in person and nobody updated the file, the script would still include them.

I couldn't run the script here, so I worked through it line by line against your file.

- **Left out because they opted out:** Tom Whitby, Paul O'Hara, Marek Sowa
- **Left out because there's no email address:** Roz Adeyemi. Roz is phone only, so someone needs to call if Roz should get the reminder.
- **Included:** Ines Caldeira, Greta Lindqvist, Dev Rahman, Alice Brandt, June Park

**Before you send:** ask Marek, "Did anyone ask to stop who isn't marked in the file, and where did those requests come in?" Then search the food bank inbox for words like "stop", "unsubscribe" and "remove". If neither turns up one of the five included people, you can send it tonight. If you can't check both, leave it until you can, because I can't see those requests from here.

**What to paste into BCC:** the script's first line will be `5 recipients`, which isn't an address, so don't paste that. It also puts each person on a separate line, which some email programs don't accept. You can skip running it this time and paste this instead:

```
ines.c@example.org, greta.l@example.org, dev.r@example.org, abrandt@example.org, june.park@example.org
```

Today is Saturday, so put the shift's actual date in the email.

**For future requests to stop:** put `yes` in that person's `opt_out` column straight away. A note in the `notes` column does nothing, and neither does another word such as "stop" in `opt_out`: the script would still include them.
