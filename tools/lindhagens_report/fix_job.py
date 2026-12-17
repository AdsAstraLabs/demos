import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = 'build_report.py'; s = open(p, encoding='utf8').read()
def R(a, b):
    global s
    assert s.count(a) == 1, ('MISS', s.count(a), a[:70]); s = s.replace(a, b)
R("JOB = 15000", "JOB = 8000  # Rasmus 12-17: small jobs 2-3k kr, full summer exterior 10-20k kr; ~4 in 10 jobs exteriors -> ~8k avg")
R("costnote=f'Räknat på {nb(JOB)} kr per jobb i snitt. Säg till om ditt snitt är ett annat, så räknar vi om. Grannorterna ({TOWN} sökningar i månaden till) ingår inte.',",
  "costnote=f'Räknat på dina egna siffror: 2 000–3 000 kr för mindre jobb och 10 000–20 000 kr för en hel fasad på sommaren. Med ungefär 4 av 10 jobb som fasader över året blir snittet runt {nb(JOB)} kr per jobb. Grannorterna ({TOWN} sökningar i månaden till) ingår inte, och inte heller att större fasadjobb ofta leder till fler jobb genom rekommendationer.',")
R("costnote=f'Based on an average job of {nb(JOB)} SEK. Tell us your real average and we will recalculate. Nearby towns ({TOWN} more searches a month) are not included.',",
  "costnote=f'Based on your own numbers: 2,000–3,000 SEK for smaller jobs and 10,000–20,000 SEK for a full exterior in summer. With about 4 in 10 jobs being exteriors over the year, the average comes to around {nb(JOB)} SEK a job. The nearby towns ({TOWN} more searches a month) are not included, nor are the referrals bigger exterior jobs often bring.',")
open(p, 'w', encoding='utf8').write(s); print('ok')
