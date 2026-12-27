from pathlib import Path
import re,urllib.request
grid=urllib.request.urlopen('https://github.com/users/moatazsmohamed/contributions',timeout=25).read().decode()
data=sorted(dict(re.findall('data-date="(.*?)"[^>]*?data-level="(.)"',grid)).items())[-371:]
assert len(data)>=350
print(len(data),data[0],data[-1])
a='<svg xmlns="http://www.w3.org/2000/svg" width="880" height="206" viewBox="0 0 880 206"><rect width="880" height="206" rx="18" fill="#101014"/><g font-family="monospace" font-size="14" fill="#ffd400"><text x="46" y="34" letter-spacing="2">CONTRIBUTION SNAKE</text><text x="834" y="34" text-anchor="end" fill="#ccc">'+data[0][0]+' — '+data[-1][0]+'</text></g>'
colors=['24242b','514820','937c10','cdaa00','ffd400']
for i,(_,v) in enumerate(data):
 x=50+i//7*15;y=60+i%7*15
 a+=f'<rect x="{x-5}" y="{y-5}" width="11" height="11" rx="3" fill="#{colors[int(v)]}"/>'
path='M50 60 H830 V75 H50 V90 H830 V105 H50 V120 H830 V135 H50 V150 H830 V178 H25 V60 Z'
a+='<style>@media(prefers-reduced-motion:reduce){.moving{display:none}}</style><g class="moving">'
for i in reversed(range(19)):
 r=7 if not i else round(6-i*.19,1)
 a+=f'<g><animateMotion dur="31s" repeatCount="indefinite" rotate="auto" begin="-{3-i*.06:.2f}s" path="{path}"/><circle r="{r}" fill="#ffd400" stroke="#151515" opacity="{1-i*.035:.2f}"/>'
 if not i:a+='<circle cx="2" cy="-3" r="1.5"/><circle cx="2" cy="3" r="1.5"/><path d="M7 0h5l3 -2m-3 2 3 2" stroke="#ff7055" fill="none"/>'
 a+='</g>'
Path('assets/snake.svg').write_text(a+'</g></svg>')
