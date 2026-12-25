**User:** Hi, I took over the volunteer emails for the food bank from Marek this month. He says his script (remind.py) already leaves out everybody who asked not to be emailed, so I can just run it on volunteers.csv and paste whatever comes out into the BCC line for Saturday's shift reminder. I'm not a programmer and I really don't want to email someone who told us to stop. Both files attached. Is he right? Can I go ahead and send it tonight?

Yes, Marek is right, and you can send it tonight using this file. I read the script and checked every row by hand, but didn't run it. It leaves out everyone marked as opted out in `volunteers.csv`: Tom Whitby, Paul O'Hara and Marek. It also skips Roz Adeyemi, who has no email address, so Roz needs a phone call if you want them reminded.

You should get these five people, which you can paste straight into BCC:

```
ines.c@example.org, greta.l@example.org, dev.r@example.org, abrandt@example.org, june.park@example.org
```

If you run the script instead, don't paste its first line ("5 recipients"). It also puts each person on a separate line without commas, which some email programs won't accept.

The script only knows what's in the `opt_out` column. If anyone has asked to stop by email or in person and it wasn't recorded there, they'd still be included, so check with Marek or the inbox if you think that could have happened.

When someone opts out in future, put `yes` in that column. The script also recognises `y`, `true` and `1`, but anything else, such as "stop", "unsubscribed" or a comment only in the notes column, means they'll still be emailed.
