"""Compare a workload under two weighting rules using only Python's standard library."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import median

DATA = Path(__file__).with_name('data')
DEFAULT = {'chat_short': 15, 'chat_reasoning': 5, 'agentic_coding_session': 1}


def read(name):
    with (DATA / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def rates():
    grouped = defaultdict(lambda: defaultdict(list))
    for row in read('estimates'):
        if row['in_reference_set'].upper() == 'TRUE':
            grouped[row['task']][row['source_id']].append(float(row['energy_wh_harmonized']))
    out = {}
    for row in read('task_defaults'):
        key = row['task_id']
        studies = grouped[key]
        weighted = median(median(points) for points in studies.values())
        out[key] = (float(row['central_wh']), weighted, len(studies))
    return out


def compare(counts, region='France'):
    grid = next((g for g in read('grid_carbon') if g['region'].casefold() == region.casefold()), None)
    if not grid:
        raise ValueError('Unknown region in grid_carbon.csv')
    if not isinstance(counts, dict) or not counts:
        raise ValueError('Provide a JSON object of task counts')
    table = rates()
    rows = []
    for task, count in counts.items():
        if task not in table or type(count) is not int or count < 0:
            raise ValueError(f'Invalid task or count for {task}')
        central, equal, sources = table[task]
        rows.append(dict(task=task, count=count, sources=sources,
                         default_wh=count*central, equal_source_wh=count*equal))
    totals = {}
    for field in ('default_wh', 'equal_source_wh'):
        wh = sum(r[field] for r in rows)
        totals[field] = round(wh, 6)
        totals[field.replace('_wh', '_g_co2e')] = round(wh*float(grid['carbon_intensity_gco2e_per_kwh'])/1000, 6)
    return dict(grid=grid['region'], year=int(grid['year']), totals=totals, activities=rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grid', default='France')
    parser.add_argument('--workload', type=Path, help='JSON file mapping task IDs to non-negative counts')
    args = parser.parse_args()
    try:
        workload = json.loads(args.workload.read_text(encoding='utf-8')) if args.workload else DEFAULT
        print(json.dumps(compare(workload, args.grid), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
