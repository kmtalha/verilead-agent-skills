# Multi-Agent Verified Lead Schema & Export Contract

## Tab 1: `Verified Leads` Columns

| # | Column | Type | Rule |
| :--- | :--- | :--- | :--- |
| 1 | Client / Business Name | Verified | Exact legal or trading name from live listing or website |
| 2 | Industry / Channel | Verified | Specialist vertical tag (e.g., `Local SMB - Dental Clinic`, `E-commerce D2C - Fashion`) |
| 3 | Location & Address | Verified | Area, street address, city, country (or verified Maps location) |
| 4 | Contact Person / Role | Verified | Publicly listed founder, owner, or manager; otherwise `Not publicly listed` |
| 5 | Public Contact Info | Verified | Official website, public phone/WhatsApp, email, or official social page |
| 6 | Matched Service(s) | Matched | 1 to 2 exact services from the user's provided list |
| 7 | Observed Need / Evidence | Verified | Specific, concrete issue observed on their live website or listing |
| 8 | Est. Budget Range | Estimated | Local currency range prefixed with `Est.` plus brief signal rationale |
| 9 | Priority / Fit | Estimated | `High`, `Medium`, or `Low` (color-coded badge in Excel) |
| 10 | Pitch Hook | Generated | 1 personalized sentence referencing the observed gap |
| 11 | Source URL | Verified | Direct clickable `http(s)://` URL used to verify the lead |
| 12 | QA Status | Verified | `Verified` (set by `lead-fact-checker`) |
| 13 | Outreach Status | Tracker | Default: `Not Contacted` |
| 14 | Notes | Tracker | Blank column for user CRM notes |

## Tab 2: `Service & Budget Summary`
- `Service Name`
- `Verified Leads Found` (`=COUNTIF('Verified Leads'!F2:F<N>, "*"&A<row>&"*")`)
- `High Priority Leads` (`=COUNTIFS('Verified Leads'!F2:F<N>, "*"&A<row>&"*", 'Verified Leads'!I2:I<N>, "High")`)
- `Typical Est. Budget`
- `Top Observed Pain Points`

## Tab 3: `Outreach Kit`
- `Client / Business Name`
- `Contact Person / Role`
- `Matched Service(s)`
- `Cold Email Subject`
- `Cold Email Body`
- `WhatsApp / DM Script`
- `LinkedIn Note`
- `Follow-Up (Day 3)`
- `Follow-Up (Day 7)`

## Tab 4: `Methodology & QA Audit`
- Research Date, Target Market & Currency, Domain Specialists Used, QA Verdict, Total Checked / Verified Passed / Filtered Count, Verified vs. Estimated field disclosure.

## Prohibited Placeholders
Never output `John Doe`, `Jane Doe`, `Jane Smith`, `ABC Corp`, `Acme Corp`, `info@example.com`, `example.com`, `555-01`, `123 Main St`, `TBD`, `Lorem ipsum`, or unverified guesses.
