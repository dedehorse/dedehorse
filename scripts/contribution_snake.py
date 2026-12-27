"""Build the animated profile calendar from GitHub's public contribution levels."""
from collections import deque
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.request import Request, urlopen


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'td' and 'data-date' in a and 'data-level' in a:
            self.days[date.fromisoformat(a['data-date'])] = int(a['data-level'])


def route(food, width):
    # Search a free path to the closest dot. Leave space to turn at the edges.
    path = [(0, 3)]
    bites = {}
    remaining = set(food)
    length = 4
    while remaining:
        blocked = set(path[-length:])
        q = deque([(path[-1], [])])
        while q:
            (x, y), moves = q.popleft()
            if (x, y) in remaining:
                path.extend(moves)
                remaining.remove((x, y))
                bites[x, y] = len(path) - 1
                length = min(30, length + 1)
                break
            for p in ((x+1,y), (x,y-1), (x,y+1), (x-1,y)):
                if -1 <= p[0] <= width and -1 <= p[1] <= 7 and p not in blocked:
                    blocked.add(p)
                    q.append((p, moves + [p]))
        else:
            # A tight cluster may enclose the head. Retry on a nonintersecting sweep.
            path = [(x, y) for x in range(width)
                    for y in (range(7) if x % 2 == 0 else range(6, -1, -1))]
            bites = {p: i for i, p in enumerate(path) if p in food}
            length = min(30, 4 + len(bites))
            break
    # Continue across the board after the last dot.
    if len(path) == 1 and not food:
        path.extend((x, 3) for x in range(1, width))
    for _ in range(width + 10):
        x, y = path[-1]
        options = [(x-1,y), (x,y+1), (x,y-1), (x+1,y)]
        valid = [p for p in options if 0 <= p[0] < width and 0 <= p[1] <= 6
                 and p not in path[-length:]]
        if not valid:
            break
        path.append(valid[0])
    return path, bites


def render(days):
    first = min(days)
    start = first - timedelta(days=(first.weekday()+1) % 7)
    grid = {((d-start).days//7, (d-start).days%7): v for d,v in days.items()}
    width = max(x for x,y in grid) + 1
    food = {p for p,v in grid.items() if v}
    path, bites = route(food, width)
    assert set(bites) == food
    frames = len(path) + 14
    dur = f'{frames * 0.105:.3f}s'
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-19 -19 {width*16+34} 146" role="img">',
           '<title>贪吃蛇 · dedehorse 的 GitHub 贡献日历</title>',
           '<style>.base{fill:#e9eef4}.c1{fill:#9be9a8}.c2{fill:#40c463}.c3{fill:#30a14e}.c4{fill:#216e39}',
           '@media(prefers-color-scheme:dark){.base{fill:#192532}.c1{fill:#0e6335}.c2{fill:#159547}.c3{fill:#2dc55e}.c4{fill:#57e978}}',
           '@media(prefers-reduced-motion:reduce){.snake{display:none}.dot{opacity:1!important}}</style>']
    def opacity(t, values):
        return (f'<animate attributeName="opacity" values="{values}" keyTimes="0;{t:.6f};0.975;1" '
                f'calcMode="discrete" dur="{dur}" repeatCount="indefinite"/>')
    for (x,y), v in sorted(grid.items()):
        rect = f'<rect x="{16*x}" y="{16*y}" width="12" height="12" rx="3"'
        svg.append(rect + ' class="base"/>')
        if v:
            svg.append(rect + f' class="dot c{v}">' +
                       opacity((bites[x,y]+1)/frames, '1;0;0;1') + '</rect>')
    colors = ['#5442d8','#6352e7','#7461f1','#8874fc','#9e88ff','#b097ff']
    times = sorted(bites.values())
    svg.append('<g class="snake">')
    for i in reversed(range(min(30, len(times)+4))):
        birth = i if i < 4 else max(i, times[i-4])
        points = [path[max(0,min(len(path)-1, k-i))] for k in range(frames+1)]
        coords = ';'.join(f'{16*x} {16*y}' for x,y in points)
        svg.append('<g opacity="0">' + opacity((birth+1)/frames,'0;1;0;0'))
        svg.append(f'<animateTransform attributeName="transform" type="translate" values="{coords}" dur="{dur}" repeatCount="indefinite"/>')
        if i:
            svg.append(f'<rect x="-1" y="-1" width="14" height="14" rx="5" fill="{colors[min(i//3,5)]}"/>')
        else:
            svg.append('<rect x="-2" y="-2" width="16" height="16" rx="6" fill="#5135d9"/>'
                       '<path stroke="white" stroke-width="2.4" stroke-linecap="round" d="M3 4v2m6-2v2"/>')
        svg.append('</g>')
    svg.append('</g></svg>')
    return '\n'.join(svg) + '\n'


if __name__ == '__main__':
    calendar = Calendar()
    if len(sys.argv) > 1:
        html = Path(sys.argv[1]).read_text(encoding='utf-8')
    else:
        req = Request('https://github.com/users/dedehorse/contributions',
                      headers={'User-Agent': 'dedehorse-profile-calendar'})
        with urlopen(req, timeout=30) as response:
            html = response.read().decode('utf-8')
    calendar.feed(html)
    if not 350 <= len(calendar.days) <= 371 or not all(v in range(5) for v in calendar.days.values()):
        raise ValueError('Unexpected contribution calendar; preserving previous SVG')
    Path('assets').mkdir(exist_ok=True)
    Path('assets/contribution-snake.svg').write_text(render(calendar.days), encoding='utf-8')
