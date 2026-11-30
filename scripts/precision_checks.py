"""Development checks for Precision rewrites. Python 3.9+, standard library only.

Original implementation based on this repository's core/S rules. Findings are
evidence for review, not a semantic verdict or ASD-STE100 conformance score.
Offsets always address the supplied text, including Markdown syntax.
"""
from collections import Counter
from decimal import Decimal
import hashlib
import json
import re


VERSION = '0.1.0'
RULES = {
    'empty-output': 'integrity',
    'protected-literal': 'integrity',
    'zh-padding': 'style',
    'zh-indirect-action': 'style',
    'zh-long-sentence': 'style',
    'en-padding': 'style',
    'en-indirect-action': 'style',
    'en-long-sentence': 'style',
    'en-noun-stack': 'style',
    'dense-sentence': 'style',
    'repeated-sentence': 'style',
    'number-change': 'fidelity',
    'negation-change': 'fidelity',
    'obligation-change': 'fidelity',
    'uncertainty-change': 'fidelity',
    'limit-change': 'fidelity',
    'condition-change': 'fidelity',
    'spelling-variant': 'style',
}
OPTIONAL_RULES = set(RULES) - {'empty-output', 'protected-literal'}
HAN = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')
WORD = re.compile(r"[A-Za-z]+(?:['’\-][A-Za-z]+)*|\d+(?:\.\d+)?")


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def load_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('Duplicate JSON key: ' + key)
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError('Invalid JSON number: ' + value)

    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique,
                      parse_constant=invalid_constant)


def nonempty(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(name + ' must be a nonempty string')
    return value


def literal_match(text, literal):
    # Do not accept Ready inside NotReady or --safe inside --safe-mode.
    # Chinese prose has no general word boundary; use the requested span as-is.
    left = r'(?<![A-Za-z0-9_-])' if re.match(r'[A-Za-z0-9_-]', literal[0]) else ''
    right = r'(?![A-Za-z0-9_-])' if re.match(r'[A-Za-z0-9_-]', literal[-1]) else ''
    return re.search(left + re.escape(literal) + right, text)


def location(text, start, end, side):
    context_start = max(text.rfind('\n', 0, start) + 1, start - 60)
    next_line = text.find('\n', end)
    context_end = min(len(text) if next_line < 0 else next_line, end + 60)
    return {'side': side, 'start': start, 'end': end,
            'line': text.count('\n', 0, start) + 1,
            'column': start - text.rfind('\n', 0, start),
            'text': text[start:end], 'context': text[context_start:context_end]}


def mask_prose(text):
    """Conservative Markdown view. Keep length/newlines for exact locations.

    This is a documented subset, not a complete Markdown/HTML renderer.
    Code, explicit block quotes, destinations and identifiers are not style prose.
    Ordinary quoted words remain prose, so uncertainty inside them is not erased.
    """
    chars = list(text)

    def hide(start, end):
        for index in range(start, end):
            if chars[index] not in '\r\n':
                chars[index] = ' '

    fence = None
    offset = 0
    front = text.startswith('---\n') or text.startswith('---\r\n')
    for index, line in enumerate(text.splitlines(keepends=True)):
        stripped = line.strip()
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if front:
            hide(offset, offset + len(line))
            if index > 0 and stripped in ('---', '...'):
                front = False
        elif fence:
            hide(offset, offset + len(line))
            if re.fullmatch(r' {0,3}' + re.escape(fence[0]) +
                            '{' + str(fence[1]) + r',}\s*', line):
                fence = None
        elif marker:
            fence = (marker[1][0], len(marker[1]))
            hide(offset, offset + len(line))
        elif re.match(r'^\s*>|^(?: {4}|\t)|^ {0,3}\[[^\]]+\]:', line):
            hide(offset, offset + len(line))
        else:
            prefix = re.match(r'^\s*(?:#{1,6}\s+|(?:\d+[.)]|[-+*])\s+)', line)
            if prefix:
                hide(offset, offset + prefix.end())
            if re.fullmatch(r'[\s|:\-]+', line):
                hide(offset, offset + len(line))
        offset += len(line)

    view = ''.join(chars)
    for match in re.finditer(r'<!--.*?(?:-->|\Z)|<(?:script|style|pre)\b[^>]*>.*?</(?:script|style|pre)>',
                             view, re.S | re.I):
        hide(*match.span())
    view = ''.join(chars)
    # Match delimiters of the same length; a shorter backtick is code content.
    cursor = 0
    while cursor < len(view):
        opening = re.search(r'`+', view[cursor:])
        if not opening:
            break
        start = cursor + opening.start()
        end = cursor + opening.end()
        closing = re.search(r'(?<!`)' + re.escape(opening[0]) + r'(?!`)', view[end:])
        if closing:
            cursor = end + closing.end()
            hide(start, cursor)
        else:
            cursor = end

    view = ''.join(chars)
    for match in re.finditer(r'!?\[[^\]\n]*\]\(', view):
        start = match.end() - 1
        depth, cursor = 1, start + 1
        while cursor < len(view) and depth:
            if view[cursor] == '\\':
                cursor += 2
                continue
            if view[cursor] == '(':
                depth += 1
            elif view[cursor] == ')':
                depth -= 1
            cursor += 1
        if depth == 0:
            hide(start, cursor)
            hide(match.start(), match.start() + (2 if match[0].startswith('!') else 1))
            hide(start - 1, start)
    view = ''.join(chars)
    patterns = [
        r'<[^>\n]+>', r'\b(?:https?://|www\.)[^\s<>]+',
        r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b',
        r'(?<!\w)(?:[A-Za-z]:[\\/]|/|\./|\.\./|~/)[\w./\\-]+',
        r'\b[A-Za-z_][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+\b',
        r'\b(?:v\d+(?:\.\d+)+|[A-Za-z]+\d+[A-Za-z0-9]*)\b',
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, view):
            hide(*match.span())
    # Formatting punctuation is not a word; table cells and lines stay separate.
    for index, char in enumerate(chars):
        if char in '*_':
            chars[index] = ' '
    return ''.join(chars)


def sentences(view, original=None):
    """Split visible prose, leaving decimals, initials and common abbreviations intact."""
    start = 0
    original = view if original is None else original
    abbreviations = {'mr.', 'mrs.', 'ms.', 'dr.', 'prof.', 'e.g.', 'i.e.', 'vs.', 'etc.'}
    for index, char in enumerate(view):
        boundary = char in '|。！？!?'
        if char == '\n':
            line_start = view.rfind('\n', 0, index) + 1
            next_end = view.find('\n', index + 1)
            if next_end < 0:
                next_end = len(view)
            current_line = view[line_start:index]
            next_line = view[index + 1:next_end]
            block_start = r'^\s*(?:#{1,6}\s|(?:\d+[.)]|[-+*])\s|>)'
            boundary = (not current_line.strip() or not next_line.strip()
                        or bool(re.match(block_start, original[index + 1:next_end]))
                        or bool(re.match(r'^\s*#{1,6}\s', original[line_start:index])))
        if char == '.':
            before = view[max(start, index - 12):index + 1].lower()
            token = before.split()[-1].lstrip('\"\'([') if before.split() else ''
            decimal = index > 0 and index + 1 < len(view) and view[index - 1].isdigit() and view[index + 1].isdigit()
            dotted = index + 1 < len(view) and view[index + 1].isalpha()
            initial = bool(re.fullmatch(r'(?:[a-z]\.)+', token))
            boundary = not (decimal or dotted or initial or token in abbreviations)
        if boundary:
            piece = view[start:index + 1]
            if piece.strip(' \t\r\n|。！？!?.'):
                left = start + len(piece) - len(piece.lstrip())
                yield left, index + 1
            start = index + 1
    if view[start:].strip():
        yield start + len(view[start:]) - len(view[start:].lstrip()), len(view)


def options(language='auto', text_type='description', skip=(), zh_attention=90):
    if language not in ('auto', 'zh', 'en') or text_type not in ('description', 'procedure'):
        raise ValueError('Unknown language or text type')
    if type(zh_attention) is not int or zh_attention < 1:
        raise ValueError('Chinese attention threshold must be a positive integer')
    unknown = set(skip) - OPTIONAL_RULES
    if unknown:
        raise ValueError('Unknown or mandatory rule: ' + ', '.join(sorted(unknown)))
    return {'language': language, 'text_type': text_type,
            'skip_rules': sorted(set(skip)), 'zh_attention': zh_attention}


def validate_case(case):
    if not isinstance(case, dict):
        raise ValueError('Each case must be an object')
    allowed = {'id', 'language', 'task', 'source', 'required', 'optional', 'protected_literals'}
    if set(case) - allowed:
        raise ValueError('Unknown case fields: ' + ', '.join(sorted(set(case) - allowed)))
    identity = nonempty(case.get('id'), 'Case ID')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*', identity):
        raise ValueError('Unsafe case ID: ' + identity)
    if case.get('language') not in ('zh', 'en'):
        raise ValueError(identity + ': language must be zh or en')
    nonempty(case.get('task'), identity + ': task')
    source = nonempty(case.get('source'), identity + ': source')
    for field in ('required', 'optional'):
        items = case.get(field)
        if not isinstance(items, list) or (field == 'required' and not items):
            raise ValueError(identity + ': ' + field + ' must be a list' + (' with at least one item' if field == 'required' else ''))
        for item in items:
            if not isinstance(item, dict) or set(item) != {'description', 'source_quote'}:
                raise ValueError(identity + ': each criterion needs description and source_quote')
            nonempty(item['description'], 'Criterion description')
            quote = nonempty(item['source_quote'], 'Criterion quote')
            if quote not in source:
                raise ValueError(identity + ': criterion quote does not occur in source')
    literals = case.get('protected_literals', [])
    if not isinstance(literals, list):
        raise ValueError(identity + ': protected_literals must be a list')
    for literal in literals:
        if not literal_match(source, nonempty(literal, 'Protected literal')):
            raise ValueError(identity + ': protected literal does not occur in source')
    # An optional range cannot contain or overlap meaning explicitly marked required.
    for opt in case['optional']:
        if any(literal_match(opt['source_quote'], literal) for literal in literals):
            raise ValueError(identity + ': an optional passage contains a protected literal')
        for req in case['required']:
            for a in re.finditer(re.escape(opt['source_quote']), source):
                for b in re.finditer(re.escape(req['source_quote']), source):
                    if max(a.start(), b.start()) < min(a.end(), b.end()):
                        raise ValueError(identity + ': optional and required quotes overlap')
    return case


ONES = dict(zip('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(), range(20)))
TENS = dict(zip('twenty thirty forty fifty sixty seventy eighty ninety'.split(), range(20, 100, 10)))
EN_NUMBER = r'(?:' + '|'.join(list(ONES) + list(TENS)) + r')(?:[ -](?:' + '|'.join(list(ONES)[1:10]) + r'))?'
ZH_NUMBER = r'[零〇一二两三四五六七八九十百千万]+'
UNIT_DATA = {
    'ms': ('time', '.001'), 'millisecond': ('time', '.001'), '毫秒': ('time', '.001'),
    's': ('time', '1'), 'second': ('time', '1'), '秒': ('time', '1'),
    'min': ('time', '60'), 'minute': ('time', '60'), '分钟': ('time', '60'),
    'h': ('time', '3600'), 'hour': ('time', '3600'), '小时': ('time', '3600'),
    'day': ('time', '86400'), '天': ('time', '86400'),
    'week': ('time', '604800'), '周': ('time', '604800'),
    '%': ('percent', '1'), 'percent': ('percent', '1'),
    'kb': ('bytes', '1000'), 'mb': ('bytes', '1000000'), 'gb': ('bytes', '1000000000'),
    'kib': ('bytes', '1024'), 'mib': ('bytes', '1048576'), 'gib': ('bytes', '1073741824'),
    'byte': ('bytes', '1'), '字节': ('bytes', '1'), 'bit': ('bits', '1'),
}
UNIT_RE = '|'.join(sorted((re.escape(x) + (r's?\b' if x.isascii() and x.isalpha() else '')
                               for x in UNIT_DATA), key=len, reverse=True))
NUMBER = re.compile(r'(?<![A-Za-z0-9_.])(?P<arabic>-?\d+(?:,\d{3})*(?:\.\d+)?)(?!\d|\.\d)|'
                    r'(?<![A-Za-z])(?P<english>' + EN_NUMBER + r')(?![A-Za-z])|'
                    r'(?P<chinese>' + ZH_NUMBER + r')', re.I)


def number_value(token):
    value = token.lower().replace(',', '')
    if re.fullmatch(r'-?\d+(?:\.\d+)?', value):
        return Decimal(value)
    words = re.split(r'[ -]', value)
    if all(x in ONES or x in TENS for x in words):
        return Decimal(sum(ONES[x] if x in ONES else TENS[x] for x in words))
    digits = dict(zip('零〇一二两三四五六七八九', (0, 0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9)))
    if all(x in digits for x in value):
        return Decimal(''.join(str(digits[x]) for x in value))
    total, section, digit = 0, 0, 0
    for char in value:
        if char in digits:
            digit = digits[char]
        else:
            unit = {'十': 10, '百': 100, '千': 1000, '万': 10000}[char]
            if unit == 10000:
                total += (section + digit or 1) * unit
                section, digit = 0, 0
            else:
                section += (digit or 1) * unit
                digit = 0
    return Decimal(total + section + digit)


def quantities(view):
    found = []
    for match in NUMBER.finditer(view):
        start, end = match.span()
        # Written numbers need a quantity context; do not read 一般 or "one another" as quantities.
        tail = view[end:]
        if match['chinese'] and not re.match(r'(?:\s*(?:' + UNIT_RE + r'|次|条|个|份|种|项|人|台|秒钟))', tail, re.I):
            continue
        if match['english']:
            follows_limit = re.search(r'\b(?:limit|maximum|minimum|at most|at least|up to)\s*:?\s*$', view[:start], re.I)
            if not follows_limit and not re.match(r'\s*(?:' + UNIT_RE + r'|times?\b|retr(?:y|ies)\b|records?\b|requests?\b|files?\b|themes?\b|items?\b)', tail, re.I):
                continue
        unit_match = re.match(r'\s*(' + UNIT_RE + ')', tail, re.I)
        unit, factor = 'number', Decimal(1)
        if unit_match:
            raw = unit_match[1].lower()
            if raw not in UNIT_DATA:
                raw = raw[:-1]
            unit, multiplier = UNIT_DATA[raw]
            factor = Decimal(multiplier)
            if unit == 'bytes':
                # Preserve the case of B/b in storage abbreviations: MB and Mb
                # are not interchangeable. Normalize all supported storage to bits.
                if raw in ('byte', '字节') or unit_match[1].endswith('B'):
                    factor *= 8
                unit = 'bits'
            end += unit_match.end()
        value = number_value(match[0]) * factor
        found.append(((unit, str(value.normalize())), start, end))
    return found


FEATURES = {
    'negation-change': (r'不得|禁止|不能|不会|不代表|不可|无需|不必|不自动|不触发|不允许|没有|\b(?:not|never|without|cannot)\b|\bno\b(?!\s+(?:more|fewer) than)|n[’\']t\b',),
    'obligation-change': (r'必须|务必|需要|须(?!要)|\b(?:must|required|mandatory)\b|\b(?:has|have) to\b',
                          r'可以|允许|(?:可(?!能))|\b(?:can|allowed|permitted|optional)\b'),
    'uncertainty-change': (r'可能|也许|或许|不一定|\b(?:may|might|could|possibly|likely|sometimes)\b',),
    'limit-change': (r'最多|至多|上限|不超过|\b(?:at most|up to|no more than|maximum|limit)\b',
                     r'至少|下限|不少于|\b(?:at least|minimum|no fewer than)\b'),
    'condition-change': (r'只有|仅当|如果|除非|之前|之后|完成后|失败时|恢复后|\b(?:if|unless|only|before|after|until|once)\b',),
}
SPELLINGS = [('colour', 'color'), ('organiser', 'organizer'), ('organise', 'organize'),
             ('behaviour', 'behavior'), ('analyse', 'analyze'), ('centre', 'center'),
             ('labelled', 'labeled')]


def check(output, source=None, task='Rewrite in S for quick reference.', settings=None,
          protected=(), case=None):
    if not isinstance(output, str) or (source is not None and not isinstance(source, str)):
        raise ValueError('Source and output must be text')
    settings = options() if settings is None else options(settings['language'], settings['text_type'],
                                                         settings['skip_rules'], settings['zh_attention'])
    if case is not None:
        validate_case(case)
        source, task = case['source'], case['task']
        protected = list(protected) + case.get('protected_literals', [])
        settings = dict(settings, language=case['language'])
    nonempty(task, 'Task')
    if source is not None:
        nonempty(source, 'Source')
    for literal in protected:
        nonempty(literal, 'Protected literal')
        if source is None or not literal_match(source, literal):
            raise ValueError('Protected literal must occur in the supplied source: ' + literal)

    findings = []

    def add(rule, severity, message, output_span=None, source_span=None):
        if rule in settings['skip_rules']:
            return
        evidence = []
        if source_span is not None:
            evidence.append(location(source, *source_span, 'source'))
        if output_span is not None:
            evidence.append(location(output, *output_span, 'output'))
        findings.append({'rule': rule, 'category': RULES[rule], 'severity': severity,
                         'message': message, 'evidence': evidence})

    if not output.strip():
        add('empty-output', 'error', 'The output is empty; no rewrite was checked.')
    for literal in sorted(set(protected)):
        if not literal_match(output, literal):
            start = literal_match(source, literal).start()
            add('protected-literal', 'error', 'An explicitly protected literal is missing or changed.',
                source_span=(start, start + len(literal)))
    view = mask_prose(output)
    patterns = {
        'zh-padding': r'从整体角度来看|在这里我们可以看到|就目前的情况而言',
        'zh-indirect-action': r'(?:进行|开展|作出|予以)(?:了)?(?:分析|检查|处理|调整|说明|更新|判断)',
        'en-padding': r'\b(?:it should be borne in mind that|from an overall perspective|as can be seen from the above)\b',
        'en-indirect-action': r'\b(?:carry out|perform|conduct) (?:an? |the )?(?:analysis|inspection|evaluation|review)\b',
    }
    for rule, pattern in patterns.items():
        if settings['language'] != 'auto' and not rule.startswith(settings['language']):
            continue
        for match in re.finditer(pattern, view, re.I):
            add(rule, 'advisory', 'Consider a more direct expression if it preserves the intended meaning.', match.span())
    previous = None
    for start, end in sentences(view, output):
        sentence = view[start:end]
        chinese = bool(HAN.search(sentence))
        language = ('zh' if chinese else 'en') if settings['language'] == 'auto' else settings['language']
        if language == 'zh' and chinese:
            count = len(HAN.findall(sentence)) + len(WORD.findall(sentence))
            if count > settings['zh_attention']:
                add('zh-long-sentence', 'advisory', f'This sentence has {count} Chinese characters/Latin tokens. Review grouping; this is not a length limit.', (start, end))
        elif language == 'en' and not chinese:
            count = len(WORD.findall(sentence))
            target = 20 if settings['text_type'] == 'procedure' else 25
            if count > target:
                add('en-long-sentence', 'advisory', f'This sentence has {count} words/tokens. The S profile suggests {target}; retain a longer sentence when precision needs it.', (start, end))
            nouns = r'(?:request|response|queue|cache|memory|allocation|configuration|deployment|validation|policy|state|token|model|service)'
            for match in re.finditer(r'\b' + nouns + r'(?:\s+' + nouns + r'){3,}\b', sentence, re.I):
                add('en-noun-stack', 'advisory', 'Several technical nouns are adjacent; consider making their relationship explicit.', (start + match.start(), start + match.end()))
        connectors = re.findall(r'并且|然后|同时|从而|进而|\b(?:and then|and|while|which|because)\b', sentence, re.I)
        if len(connectors) >= 3:
            add('dense-sentence', 'advisory', 'Several clauses are linked. Check whether grouping would help without separating a condition from its action.', (start, end))
        normalized = re.sub(r'\s+', ' ', sentence).strip().casefold()
        if previous and len(normalized) >= 12 and previous[0] == normalized:
            add('repeated-sentence', 'advisory', 'An adjacent sentence repeats. Keep it if separate conditional branches need it.', (start, end))
        previous = (normalized, start, end)

    if source is not None:
        full_source_view = mask_prose(source)
        source_view = full_source_view
        # Only explicitly annotated optional passages are excluded. Never infer optionality
        # from the candidate having omitted a passage.
        if case:
            chars = list(source_view)
            for item in case['optional']:
                for match in re.finditer(re.escape(item['source_quote']), source):
                    for index in range(*match.span()):
                        if chars[index] not in '\r\n':
                            chars[index] = ' '
            source_view = ''.join(chars)
        source_numbers, output_numbers = quantities(source_view), quantities(view)
        left, right = Counter(x[0] for x in source_numbers), Counter(x[0] for x in output_numbers)
        # Counts differ legitimately when repeated constraints are merged. Compare distinct
        # normalized quantities; relationships and duplication remain a semantic review task.
        full_left = {x[0] for x in quantities(full_source_view)}
        missing, added = set(left) - set(right), set(right) - full_left
        if missing or added:
            src = next(((a, b) for key, a, b in source_numbers if key in missing), None)
            dst = next(((a, b) for key, a, b in output_numbers if key in added), None)
            add('number-change', 'review', 'Quantities differ after supported unit/number normalization. Check necessity, units and which object each value belongs to; a difference is not automatically an error.', dst, src)
        for rule, patterns in FEATURES.items():
            source_matches = [list(re.finditer(p, source_view, re.I)) for p in patterns]
            output_matches = [list(re.finditer(p, view, re.I)) for p in patterns]
            full_matches = [bool(re.search(p, full_source_view, re.I)) for p in patterns]
            if any((bool(a) and not b) or (bool(b) and not full)
                   for a, b, full in zip(source_matches, output_matches, full_matches)):
                src = next((x[0].span() for x in source_matches if x), None)
                dst = next((x[0].span() for x in output_matches if x), None)
                add(rule, 'review', 'A meaning-bearing cue changed. Compare the task and the affected conditions; equivalent wording or an allowed omission may explain it.', dst, src)
        for british, american in SPELLINGS:
            for old, new in ((british, american), (american, british)):
                src = re.search(r'\b' + old + r'\b', source_view, re.I)
                dst = re.search(r'\b' + new + r'\b', view, re.I)
                if src and dst and not re.search(r'\b' + new + r'\b', source_view, re.I):
                    add('spelling-variant', 'advisory', 'The output changes a source spelling variant. Keep it only if the task requests the change.', dst.span(), src.span())

    findings.sort(key=lambda f: (f['rule'], [(e['side'], e['start']) for e in f['evidence']]))
    counts = {level: sum(f['severity'] == level for f in findings) for level in ('error', 'review', 'advisory')}
    required = []
    for item in case['required'] if case else []:
        start = source.index(item['source_quote'])
        required.append({'description': item['description'], 'status': 'pending',
                         'source': location(source, start, start + len(item['source_quote']), 'source'),
                         'output_evidence': [], 'notes': ''})
    return {
        'schema_version': 1, 'checker_version': VERSION,
        'status': 'blocked' if counts['error'] else 'checks_completed',
        'settings': settings, 'counts': counts, 'findings': findings,
        'inputs': {'task': task, 'source': source, 'output': output},
        'semantic_review': {'status': 'required' if source is not None else 'not_checked',
                            'criteria': required, 'reviewer': None,
                            'readability': {'status': 'pending', 'notes': ''},
                            'note': 'No semantic reviewer was run. Zero findings is not a fidelity pass. Review necessary meaning and readability separately.'},
    }


def add_options(parser):
    parser.add_argument('--format', choices=('text', 'json'), default='text')
    parser.add_argument('--text-type', choices=('description', 'procedure'), default='description')
    parser.add_argument('--skip-rule', action='append', default=[], choices=sorted(OPTIONAL_RULES))
    parser.add_argument('--zh-attention', type=int, default=90,
                        help='Chinese attention threshold, not an enforced length limit')


def render(report):
    lines = [f"{report['status']}: {report['counts']['error']} errors, {report['counts']['review']} review prompts, {report['counts']['advisory']} style suggestions."]
    for finding in report['findings']:
        lines.append(f"[{finding['severity']}] {finding['rule']}: {finding['message']}")
        for evidence in finding['evidence']:
            lines.append(f"  {evidence['side']}:{evidence['line']}:{evidence['column']} {evidence['text']!r}")
            if evidence['context'] != evidence['text']:
                lines.append('    Context: ' + evidence['context'])
    lines.append(report['semantic_review']['note'])
    for criterion in report['semantic_review']['criteria']:
        lines.append('[pending] ' + criterion['description'])
    return '\n'.join(lines)
