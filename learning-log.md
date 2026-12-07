# Learning Log

## 2026-12-02 — Frontend, backend, database, API + first script

### Concepts
- **Frontend** = what the user sees and clicks (the SDR taking the request)
- **Backend** = the logic and rules (Deal Desk / Sales Ops)
- **Database** = where data is stored permanently (the system of record)
- **API** = the agreed way for systems to ask each other for things (the standard order form)
- Rule of thumb: *the frontend suggests, the backend decides, the database remembers, and the API is how they talk.*

### Quiz takeaways
1. **Stale data on screen?** Check the database directly. Old value there → the save failed. New value there → the read is wrong (often a cache).
2. **Integrations (e.g. Gong → CRM)** go through the API, and the backend still checks the data.
3. **Business rules belong in the backend.** The frontend is only a helper. Integrations and imports skip the frontend entirely, so a frontend-only rule can be bypassed.

### Built
- `companies.csv`: 5 companies with name, country and employee count
- `filter_companies.py`: prints Nordic companies with more than 50 employees
- Result: Lunar, Pleo, WSA, Spotify. Opally was excluded (about 5 employees).

### Lesson from the script
A script only knows the data you give it and the rules you write down. I predicted "same industries" mattered, but the CSV has no industry column, so the script couldn't check it.

### My reflection
**What I built:** I built a script that filters the companies based on prompts and rules that was important for my sales outreach.

**What surprised me:** I was surprised that the filters I gave were actual filters. I was confused because I thought they were prompts to find more similar companies.

**One thing I don't understand yet:** The question to ask a vendor about their Salesforce integration: "native API" vs. "through Zapier". Is it about being open, and therefore not a flex?

**Answer:** It's not about open source. Salesforce's API is available to any tool with permission, so "we integrate with Salesforce" on its own is a low bar. The real question is *how*:
- **Native** = the vendor built and maintains the connection to Salesforce's API itself. It's usually deeper (more fields, two-way, near real-time).
- **Through Zapier** = a third-party tool connects the two. It works, but it's often shallower, can be delayed, may cost extra, and is one more thing that can break.

### Next steps
- [ ] Add an `industry` column + rule (e.g. only fintech)
- [ ] Learn how authentication / API keys work

My reflection

## 2026-12-04 – Missing Semester
- Clicked: I think what clicked was that we can do this is interface or frontend, but this was is way faster
- Still fuzzy: I think it's still fuzzy of like why I exactly need to locate each file, being able to rename them and stuff here in terminal. I could just do it on the frontend, like locate it and rename it, not sure of the advantages and why the commands help me so far. But maybe I will learn more about the benefits and the need to learn 

I made the Roadmap better at explaining the steps today by telling claude to be more precise and specific.


Prediction Part B The HubSpot export script


I think 6 companies will come back, since I created 5 companies and the HubSpot company was there as a default... But maybe only 5, since Opally only has 1-5 employees and last time we asked for plus 50 and in the Nordics, so perhaps only 5. But this script doesn't say anything about +50, so I think 6 companies will come out. I am not sure what HubSpots answer will look like, it will probably approve and come back with quite a few blanks...

What came out:

The amount of companies employee count and country matched, it's what I predicted although I dind not write everything. It basically came abck with all the data that was filled in, which makes sense.

Step 9: Things I did not expect

I did not expect it to return with when the company was created, that was a surprise. Also when it was updated at last. And that each company has a unique company ID, I figure youcan do some cool things with that.

ID: Useful to spot duplicates, companies might have similar names but each has a unique ID.
Create Date: Useful for asking: How many companies did we create this month?", or how long it has sat without becoming a deal.

Last updated: Efficiency: instead of fetching everything every time, a script can ask for "only what changed since yesterday". That matters when you have 10,000 records instead of five.
Stale records: "not touched in 90 days" is a classic follow-up trigger.

Part C, Sunday Week 1:
• Could you explain this week's build without notes? (yes / partly / no)
	Somewhat I think I could, so I would say partly.
• How many errors did you fix on your own?
	I think I got help with all of the errors to be honest. And I had to tell Claude to make the guide more readable to someone who isn't a software developer, make it more understandable. So I think that also triggered my need to ask for more help along the way.
• How often were your predictions right?
	I would say surprisingly oftena actually! 
• Did Claude Code get it right on the first plan, or did you have to correct it?
	I had to correct the plan a lot a long the way honestly. So maybe that could be on my part, not stressing the fact that I'm basically like an idiot with this stuff, but with an eager to learn. But along the way it's I changed a lot.