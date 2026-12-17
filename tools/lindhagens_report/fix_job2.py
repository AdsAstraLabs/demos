import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = 'build_report.py'; s = open(p, encoding='utf8').read()
s, n = re.subn(r"JOB = 8000  #[^\n]*", "JOB = 15000  # Luke 12-17: target avg as SEO brings bigger jobs; Rasmus today ~4-5k\nJOB_NOW = 4500", s); assert n == 1
s, n = re.subn(r"costnote=f'Räknat på dina egna siffror:[^\n]*',",
  "costnote=f'Räknat på {nb(JOB)} kr per jobb: snittet när synligheten och recensionerna ger dig fler fasader och större jobb, och priserna kan följa med. Med ditt snitt idag (4 000–5 000 kr) är det redan {nb(round(lo*JOB_NOW,-3))}–{nb(round(hi*JOB_NOW,-3))} kr i månaden. Grannorterna ({TOWN} sökningar i månaden till) ingår inte.',", s); assert n == 1
s, n = re.subn(r"costnote=f'Based on your own numbers:[^\n]*',",
  "costnote=f'Based on {nb(JOB)} SEK a job: the average once the visibility and reviews bring you more facades and bigger jobs, with prices that can follow. At your average today (4,000–5,000 SEK) it is already {nb(round(lo*JOB_NOW,-3))}–{nb(round(hi*JOB_NOW,-3))} SEK a month. The nearby towns ({TOWN} more searches a month) are not included.',", s); assert n == 1
open(p, 'w', encoding='utf8').write(s); print('ok')
