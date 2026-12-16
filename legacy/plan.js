/* Day-by-day plan from 10 Dec 2026 to the last exam on 7 Jan 2027.
   Rules: the nearest exam gets the longest block; every other live subject keeps a short daily block so it is
   spaced, not crammed; the day before an exam is lighter; each exam is followed by the next subject that afternoon.
   Each entry: [subject id, minutes, what to do]. Exams: {exam:id}. */
window.HUB_PLAN={
"2026-12-10":[["ca",120,"Processor chapter (D1–D5) from the new lectures, then its chapter summary"],["algebra",60,"Due reviews, then one Logic topic"],["prog",30,"Question bank practice: C1–C4"]],
"2026-12-11":[["ca",120,"Number systems N1–N8: one pass, then 10 generated questions"],["algebra",60,"Logic topics, exercises on paper"],["prog",30,"Question bank practice: C5–C6"]],
"2026-12-12":[["ca",120,"Boolean algebra, gates and K-maps (B, G, K topics)"],["algebra",90,"Finish Logic, then the Logic chapter summary"],["ics",30,"Skim Week 1 slides "]],
"2026-12-13":[["ca",120,"Combinational circuits: adders, decoders, multiplexers"],["algebra",90,"Relations topics"],["prog",30,"Question bank practice: C7–C8"]],
"2026-12-14":[["ca",120,"MIPS assembly P1–P7 with generated encode/decode questions"],["algebra",60,"Number theory topics"],["ics",45,"Weeks 1–2: data representation"]],
"2026-12-15":[["ca",120,"All CA chapter summaries: blank-page recall first"],["algebra",60,"Linear algebra: systems and matrices"],["prog",30,"Question bank practice: C9–C10"]],
"2026-12-16":[["ca",120,"Practice exam A under time, then mark it"],["algebra",60,"Linear algebra: determinants"],["ics",45,"Weeks 3–4"]],
"2026-12-17":[["ca",90,"Fix the weak topics from exam A with the generator"],["algebra",90,"Vector spaces and linear maps"],["ics",45,"Weeks 3–4 recall"],["calc",30,"Limits: slides chapter 1–2 "]],
"2026-12-18":[["ca",120,"Practice exam B under time, then mark it"],["algebra",60,"Due reviews + textbook practice"],["ics",45,"Weeks 5–6: AI and machine learning"]],
"2026-12-19":[["ca",120,"Generator on Harder for your 5 weakest topics"],["algebra",90,"2019/20 practice test under time"],["ics",60,"Weeks 5–6 recall"],["calc",30,"Derivatives"]],
"2026-12-20":[["ca",90,"Both exercise sheets again, without notes"],["algebra",60,"Fix the practice test mistakes"],["ics",60,"Weeks 7–8: deep learning"],["calc",30,"Derivative rules practice"]],
"2026-12-21":[["ca",120,"Mixed practice + all due reviews"],["algebra",60,"Due reviews"],["ics",60,"IoT slides"],["prog",30,"Question bank: 25 mixed"]],
"2026-12-22":[["ca",90,"Light day: chapter recall pages and due reviews only. Sleep early."],["algebra",30,"Due reviews"]],
"2026-12-23":[{"exam":"ca"},["algebra",60,"Afternoon, light: due reviews"]],
"2026-12-24":[["algebra",150,"2022/23 final under time (90 min), then mark it"],["ics",60,"Weeks 1–4 recall"],["calc",30,"Applications of derivatives"]],
"2026-12-25":[["algebra",120,"2020/21 final under time, then mark it"],["ics",90,"Weeks 5–8 recall + explain-why questions"]],
"2026-12-26":[["algebra",120,"Weakest topics from both finals + textbook practice"],["ics",90,"Full mixed recall"],["calc",30,"Integrals: Riemann sums, FTC"],["law",30,"Chapters 1–2: law and the state, personal data"]],
"2026-12-27":[["algebra",90,"Chapter summaries; finish your two-sided A4 sheet"],["ics",60,"Due reviews"],["calc",30,"Integration techniques"]],
"2026-12-28":[{"exam":"algebra"},["ics",120,"Afternoon: everything you flagged as weak"]],
"2026-12-29":[["ics",180,"Full recall day: every week, then practice questions"],["calc",60,"Integration techniques practice"]],
"2026-12-30":[{"exam":"ics"},["calc",120,"Afternoon: limits and derivatives practice"]],
"2026-12-31":[["calc",180,"Exercise sheet: limits, continuity, derivatives"],["law",60,"Article cards: Art. 4, 5, 6"],["prog",30,"Question bank: 25 mixed"]],
"2027-01-01":[["calc",180,"Exercise sheet: applications, integrals"],["law",60,"Article cards: Art. 9, 12–22"],["prog",30,"Question bank: weakest topic"]],
"2027-01-02":[["calc",180,"Timed mixed practice set, then mark it"],["law",60,"Scenarios in four steps"]],
"2027-01-03":[["calc",150,"Weak techniques + due reviews"],["law",60,"Art. 77–84 remedies and fines"],["prog",30,"Question bank: 25 mixed"]],
"2027-01-04":[{"exam":"calc"},["law",150,"Afternoon: all chapters, scenarios"]],
"2027-01-05":[["law",90,"Morning: article cards and three scenarios"],{"exam":"law"},["prog",60,"Evening: question bank, 25 in 45 min"]],
"2027-01-06":[["prog",240,"Full timed exam (50 questions) twice, with review in between"]],
"2027-01-07":[["prog",60,"Morning, light: your trap list and open-book index"],{"exam":"prog"}]
};
