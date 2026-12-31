import json
from pathlib import Path
def W(steps, check, trap): return {'steps': [{'t': a, 'b': b} for a, b in steps], 'check': check, 'trap': trap}
def PICK(x, o, v): return {"x": x, "s": {"t": "pick", "o": o, "v": v}}      # one right option, v = its index
def MANY(x, o, v): return {"x": x, "s": {"t": "many", "o": o, "v": v}}      # several right options, v = [indexes]
def ORD(x, o, show): return {"x": x, "s": {"t": "ord", "o": o, "show": show}}  # o in the RIGHT order, show = order at the start, e.g. [2,0,1]
def FLOW(title, steps, end): return [{"flow": {"title": title, "steps": [{"q": q, "yes": y} for q, y in steps], "end": end}}]  # question by question; "no" goes on
T = {}
T['R2'] = dict(
 objectives=["Say what a purpose must look like: specified, explicit, legitimate", "Decide whether a new use is allowed: consent, a law, or compatible", "Use the five factors of Art. 6(4) on a case"],
 cards=[["What does purpose limitation say, and where?", "Collect for **specified, explicit and legitimate** purposes, and don't use the data later in a way that is **incompatible** with them. **Art. 5(1)(b)**."],
  ["Name the three ways to a new purpose.", "**New consent**, a **legal provision**, or a **compatible** purpose (Art. 6(4))."],
  ["Which five factors decide about compatibility?", "**Link**, **context**, **nature of the data**, **consequences**, **safeguards**.", "Art. 6(4)."],
  ["Which further purposes are deemed compatible?", "**Archiving in the public interest, scientific or historical research, statistics**, with the safeguards of Art. 89(1)."],
  ["Why is “to improve our services” not a good purpose?", "It is **too vague**. A purpose must be stated precisely **before** the data are collected."],
  ["What is function creep?", "Data collected for one feature are **quietly reused** for something else, for example advertising."]],
 pairs=[["Specified", "stated precisely before collection"], ["Context", "what people reasonably expect"], ["Safeguards", "encryption or pseudonymisation"], ["Nature of the data", "health data weigh more"], ["Research", "deemed compatible under Art. 89(1)"], ["Function creep", "quiet reuse for something else"]],
 mistakes=["“We collected the data lawfully, so we may use them for anything.” Lawful collection covers only the **named purpose**.", "Thinking every new purpose is forbidden. **Consent, a law or compatibility** can allow it.", "Calling a use compatible because it is useful for the company. The question is what **people expect** and what could happen **to them**."],
 summary=["Art. 5(1)(b): the purpose is fixed before collection and stays attached to the data.", "New purpose: look for new consent, a law, or compatibility under Art. 6(4).", "Research, statistics and archiving count as compatible, but only with safeguards."],
 visual=FLOW("May we use the data for something new?", [("Did the person give **new consent** for it?", "allowed"), ("Does a **law** allow it?", "allowed"), ("Is it public archiving, **research or statistics** with safeguards?", "deemed compatible, allowed"), ("Do the five factors of **Art. 6(4)** say compatible?", "allowed, but inform the person first")], "Four times no: **not allowed**, Art. 5(1)(b)."),
 heads=[[0, "Deciding on cases"]],
 hints={0: ["There are two halves: what you do when you collect, and what you may not do later.", "The first half has three adjectives for the purpose.", "The second half uses the word incompatible. The article is in Art. 5(1)."],
  1: ["Two factors look at the purposes and the situation, one at the data, one at the person, one at protection.", "Start with the connection between the old and the new purpose, then what people expect.", "The fourth asks what could happen to the person, the fifth is about encryption or codes."],
  2: ["There is no new consent, so test compatibility.", "Go through the five factors: is the new use close to the old one, and are single customers looked at?", "Notice three words in the question: aggregate, pseudonymised, tells."],
  3: ["Art. 5(1)(b) names them itself.", "One is about keeping documents for society, two are about knowledge.", "Don't forget the condition: Art. 89(1)."]},
 walks={0: W([("Collecting", "The purpose must be **specified, explicit and legitimate**, and fixed before you collect."), ("Later use", "No further use that is **incompatible** with this purpose."), ("Article", "**Art. 5(1)(b)**.")], "Your answer has both halves and the article.", "Writing only “use data for one purpose”. A compatible purpose is allowed."),
  1: W([("The purposes", "**Link** between the old and the new purpose."), ("The situation", "**Context**: the relationship, and what people reasonably expect."), ("The data", "**Nature**: special categories and criminal data weigh heavily."), ("The person", "Possible **consequences**."), ("Protection", "**Safeguards** such as encryption or pseudonymisation.")], "Five factors, Art. 6(4).", "Adding things like company size or profit. They are not factors."),
  2: W([("Issue", "May shopping history be used for an analysis of trends?"), ("Rule", "Art. 5(1)(b) and the test of Art. 6(4)."), ("Apply", "The link is close, customers can expect it and are told, only trends are studied, and the names are replaced by codes."), ("Conclusion", "**Likely compliant**.")], "Every factor has a fact from the case.", "Saying “not compliant” only because there is no new consent. Compatibility is a door of its own."),
  3: W([("Look into Art. 5(1)(b)", "It names three groups."), ("Name them", "**Archiving in the public interest**, **scientific or historical research**, **statistics**."), ("Add the condition", "Only with the **safeguards of Art. 89(1)**, for example pseudonymisation.")], "Three groups and one condition.", "Forgetting the safeguards. Market research to sell more is not automatically covered.")},
 p={0: [PICK("Which article?", ["Art. 5(1)(c)", "Art. 5(1)(b)", "Art. 6(1)(a)", "Art. 5(2)"], 1), MANY("The purpose must be …", ["specified", "optional", "explicit", "profitable", "legitimate"], [0, 2, 4])],
  1: [MANY("Which are factors of Art. 6(4)?", ["link between the purposes", "size of the company", "context and expectations", "nature of the data", "expected profit", "consequences for people", "safeguards"], [0, 2, 3, 5, 6])],
  2: [PICK("Verdict", ["not compliant, no new consent", "likely compliant", "not personal data at all"], 1)],
  3: [MANY("Deemed compatible, with safeguards:", ["scientific research", "targeted advertising", "archiving in the public interest", "credit scoring", "statistics"], [0, 2, 4])]},
 mcqHints={"w47": ["What was the purpose when the users gave their data?", "Nobody told them about the advertisers. Does accepting terms change that?"], "w48": ["Can a new purpose get a basis of its own?", "The box is separate, explained and voluntary."],
  "w49": ["Art. 5(1)(b) names three groups.", "Three options are only about money."], "w50": ["Remember the five: link, context, nature, consequences, ...", "One option says something about the firm, not about the data or the people."]})
Path(__file__).with_suffix('.json').write_text(json.dumps(T, ensure_ascii=False, indent=1), 'utf-8')
