"""Check HumanityLoop 1.1 policy agreement and missed actions using only task totals."""
import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

DATA = Path(__file__).with_name('counts.csv')
TASKS = ('seat', 'gate', 'shuttle', 'departure', 'stop')
FIELDS = ('task', 'rows', 'required', 'text_false_yes', 'text_missed',
          'checked_false_yes', 'checked_missed')


@dataclass(frozen=True)
class Counts:
    rows: int
    required: int
    false_yes: int
    missed: int

    def __post_init__(self):
        if not (self.rows > 0 and 0 <= self.required <= self.rows
                and 0 <= self.false_yes <= self.rows - self.required
                and 0 <= self.missed <= self.required):
            raise ValueError('Inconsistent decision counts')

    @property
    def matches(self):
        return self.rows - self.false_yes - self.missed


def read_counts(path=DATA):
    tasks = {}
    with path.open(encoding='utf-8', newline='') as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError('Unexpected columns')
        for row in reader:
            name = row['task']
            if None in row or None in row.values() or name in tasks or name not in TASKS:
                raise ValueError('Malformed or duplicate task')
            n, required, fp, fn, guarded_fp, guarded_fn = [int(row[k]) for k in FIELDS[1:]]
            tasks[name] = (Counts(n, required, fp, fn), Counts(n, required, guarded_fp, guarded_fn))
    if set(tasks) != set(TASKS):
        raise ValueError('Incomplete task set')
    return tasks


def pool(rows):
    """Sum counts first so small tasks are weighted by their actual denominators."""
    return Counts(*(sum(getattr(r, field) for r in rows) for field in Counts.__dataclass_fields__))


def ratio(n, total):
    return f'{n}/{total} ({n/total:.1%})' if total else 'n/a'


def report(data, task='all'):
    if task == 'all':
        arms = [pool(list(group)) for group in zip(*data.values())]
    else:
        arms = data[task]
    lines = [f'HumanityLoop 1.1  |  {task}  |  synthetic policy targets',
             f'{"System":<19}{"Agreement":<20}{"False approvals":<20}Missed actions']
    for label, r in zip(('Text only', 'Text + checks'), arms):
        lines.append(f'{label:<19}{ratio(r.matches, r.rows):<20}'
                     f'{ratio(r.false_yes, r.rows - r.required):<20}{ratio(r.missed, r.required)}')
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', choices=('all', *TASKS), default='all')
    args = parser.parse_args()
    print(report(read_counts(), args.task))


if __name__ == '__main__':
    main()
