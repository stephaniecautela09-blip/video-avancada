"""Gera narração (Edge TTS pt-BR), legendas, quadros e o MP4 final.

Uso:
  python build.py tts        # sintetiza (com cache) todas as falas
  python build.py preview    # PNG do estado final de cada cena (para conferir o layout)
  python build.py render     # vídeo completo + roteiro_video.md
"""
import asyncio
import hashlib
import json
import math
import os
import re
import ssl
import subprocess
import sys
import wave

import numpy as np

import engine as E
from roteiro import SCENES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.environ.get('VIDEO_WORK', os.path.join(ROOT, '.work'))
CACHE = os.path.join(WORK, 'tts')
SEG = os.path.join(WORK, 'seg')
OUT_MP4 = os.path.join(ROOT, 'video_CPC31_CPC48.mp4')
OUT_MD = os.path.join(ROOT, 'roteiro_video.md')
VOICE = 'pt-BR-FranciscaNeural'
RATE = '+10%'
SR = 24000
CA_BUNDLE = '/root/.ccr/ca-bundle.crt'

SPEECH = [
    (r'Lei 12\.973/2014', 'Lei 12.973, de 2014'),
    (r'\bart\.', 'artigo'),
    (r'\bIR/CSLL\b', 'imposto de renda e C S L L'),
    (r'\bIR e (a )?CSLL\b', r'imposto de renda e \1C S L L'),
    (r'\bCSLL\b', 'C S L L'),
    (r'\bVJORA\b', 'V J O R A'),
    (r'\bVJR\b', 'V J R'),
    (r'\bVJ\b', 'valor justo'),
    (r'\bVC\b', 'valor contábil'),
    (r'\bIR\b', 'imposto de renda'),
    (r'\bDRE\b', 'D R E'),
    (r'\bPL\b', 'P L'),
    (r'\bAAP\b', 'Ajustes de Avaliação Patrimonial'),
    (r'\bANCMV\b', 'ativo mantido para venda'),
    (r'\bLALUR\b', 'Lalur'),
    (r'\bLAIR\b', 'Lair'),
    (r'\bOLX\b', 'O L X'),
    (r'\bCias\b', 'Companhias'),
    (r'\bCia\.', 'Companhia'),
    (r'\bX(\d)\b', r'xis \1'),
    (r'nº', 'número'),
    (r'\b1º', 'primeiro'),
    (r'B3\.3\.6', 'B 3 3 6'),
    ('−', ' menos '), ('×', ' vezes '), ('→', ', '), ('=', ' igual a '),
    ('“', ''), ('”', ''),
]


def to_speech(s):
    s = E.strip_markup(s)
    for a, b in SPEECH:
        s = re.sub(a, b, s)
    return re.sub(r'\s+', ' ', s).strip()


# ------------------------------------------------------------------ TTS
def key_for(text):
    return hashlib.sha1(f'{VOICE}|{RATE}|{text}'.encode()).hexdigest()[:16]


async def synth_one(text, sem):
    import edge_tts
    import edge_tts.communicate as ecom
    ecom.SSL_CTX = ssl.create_default_context(cafile=CA_BUNDLE)
    k = key_for(text)
    mp3, js = os.path.join(CACHE, k + '.mp3'), os.path.join(CACHE, k + '.json')
    if os.path.exists(mp3) and os.path.exists(js) and os.path.getsize(mp3) > 0:
        return
    async with sem:
        for attempt in range(5):
            try:
                com = edge_tts.Communicate(text, VOICE, rate=RATE, boundary='WordBoundary')
                audio, words = bytearray(), []
                async for ch in com.stream():
                    if ch['type'] == 'audio':
                        audio += ch['data']
                    elif ch['type'] == 'WordBoundary':
                        words.append((ch['offset'] / 1e7, ch['duration'] / 1e7, ch['text']))
                if not audio:
                    raise RuntimeError('áudio vazio')
                with open(mp3, 'wb') as f:
                    f.write(audio)
                with open(js, 'w') as f:
                    json.dump(words, f, ensure_ascii=False)
                return
            except Exception as ex:  # noqa: BLE001
                print('  tts retry', attempt, ex)
                await asyncio.sleep(2 + attempt * 3)
        raise RuntimeError('falha TTS: ' + text[:60])


def all_beats():
    for sc in SCENES:
        for bt in sc.beats:
            yield sc, bt


def run_tts():
    os.makedirs(CACHE, exist_ok=True)
    texts = sorted({to_speech(bt.say or bt.sub) for _, bt in all_beats()} - {''})
    todo = [t for t in texts if not os.path.exists(os.path.join(CACHE, key_for(t) + '.json'))]
    print(f'falas: {len(texts)} · a sintetizar: {len(todo)}')

    async def main():
        sem = asyncio.Semaphore(4)
        await asyncio.gather(*[synth_one(t, sem) for t in todo])
    if todo:
        asyncio.run(main())


def decode(mp3):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16)


def load_timing():
    """Preenche duração, áudio e palavras de cada fala."""
    for sc, bt in all_beats():
        bt.speech = to_speech(bt.say or bt.sub)
        if not bt.speech:
            bt.dur, bt.words, bt.audio = 0.0, [], None
            continue
        k = key_for(bt.speech)
        pcm = decode(os.path.join(CACHE, k + '.mp3'))
        loud = np.nonzero(np.abs(pcm.astype(np.int32)) > 400)[0]
        end = (loud[-1] + int(0.12 * SR)) if len(loud) else len(pcm)
        pcm = pcm[:min(end, len(pcm))]
        bt.audio = pcm
        bt.dur = len(pcm) / SR
        with open(os.path.join(CACHE, k + '.json')) as f:
            raw = json.load(f)
        bt.words = [(o, txt) for o, d, txt in raw]
        bt.wdur = raw


def word_chars(bt):
    """Posição (em caracteres da fala) de cada palavra anunciada pelo TTS."""
    pos, cur = [], 0
    low = bt.speech
    for o, d, txt in bt.wdur:
        j = low.find(txt, cur)
        if j < 0:
            j = cur
        pos.append((j, o, o + d))
        cur = j + len(txt) if j >= cur else cur
    return pos


def subs_for_scene(sc):
    subs = []
    for bt in sc.beats:
        if not bt.speech:
            continue
        chunks = E.chunk_sub(bt.sub)
        if not chunks:
            continue
        wpos = word_chars(bt)
        starts = []
        acc = 0
        for i, ch in enumerate(chunks):
            if i == 0:
                starts.append(0.0)
            else:
                cpos = acc
                t = None
                for j, o, _ in wpos:
                    if j >= cpos:
                        t = o
                        break
                if t is None:
                    t = bt.dur * cpos / max(1, len(bt.speech))
                starts.append(max(0.0, t - 0.05))
            acc += len(to_speech(ch)) + 1
        end_all = bt.start + bt.dur + min(bt.gap, 0.5)
        for i, ch in enumerate(chunks):
            a = bt.start + starts[i]
            b = bt.start + starts[i + 1] if i + 1 < len(chunks) else end_all
            if b - a > 0.05:
                subs.append((a, b, ch))
    return subs


def timeline():
    load_timing()
    off = 0.0
    for sc in SCENES:
        E.resolve_scene(sc)
        sc.nframes = int(math.ceil(sc.dur * E.FPS))
        sc.offset = off
        off += sc.nframes / E.FPS
    total = off
    for sc in SCENES:
        sc.subs = subs_for_scene(sc)
    return total


# ------------------------------------------------------------------ preview
def preview():
    total = timeline()
    os.makedirs(os.path.join(WORK, 'preview'), exist_ok=True)
    from PIL import Image
    for i, sc in enumerate(SCENES):
        r = E.Renderer(sc, sc.offset, total, sc.subs)
        f = max(0, sc.nframes - int(0.6 * E.FPS))
        # usa o último quadro antes do fade com legenda do último trecho
        img = Image.frombytes('RGB', (E.W, E.H), r.frame(f))
        img.save(os.path.join(WORK, 'preview', f'{i:02d}.png'))
    print(f'total: {total / 60:.2f} min · cenas: {len(SCENES)}')


# ------------------------------------------------------------------ render
TOTAL = None


def render_one(i):
    sc = SCENES[i]
    out = os.path.join(SEG, f'{i:03d}.mp4')
    if os.path.exists(out) and os.path.exists(out + '.ok'):
        return i
    r = E.Renderer(sc, sc.offset, TOTAL, sc.subs)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{E.W}x{E.H}', '-r',
           str(E.FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-tune', 'animation',
           '-pix_fmt', 'yuv420p', '-g', '60', '-threads', '2', '-r', str(E.FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(sc.nframes):
        p.stdin.write(r.frame(f))
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f'ffmpeg falhou na cena {i}')
    open(out + '.ok', 'w').close()
    return i


def fmt_t(s):
    return f'{int(s // 60):02d}:{int(s % 60):02d}'


def build_audio(total):
    n = int(round(total * SR)) + SR
    mix = np.zeros(n, dtype=np.int32)
    for sc in SCENES:
        for bt in sc.beats:
            if bt.audio is None:
                continue
            a = int(round((sc.offset + bt.start) * SR))
            mix[a:a + len(bt.audio)] += bt.audio.astype(np.int32)
    mix = np.clip(mix, -32768, 32767).astype(np.int16)
    path = os.path.join(WORK, 'narracao.wav')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(mix.tobytes())
    return path


def write_chapters(total):
    path = os.path.join(WORK, 'chapters.txt')
    chs = [(sc.offset, sc.chapter) for sc in SCENES if sc.chapter]
    lines = [';FFMETADATA1', 'title=CPC 31 e CPC 48 — vídeo de estudo']
    for k, (t, name) in enumerate(chs):
        end = chs[k + 1][0] if k + 1 < len(chs) else total
        lines += ['[CHAPTER]', 'TIMEBASE=1/1000', f'START={int(t * 1000)}', f'END={int(end * 1000)}',
                  f'title={name}']
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    return path


def write_md(total):
    L = ['# Roteiro narrado — CPC 31 e CPC 48', '',
         'Vídeo de estudo para a prova de Contabilidade Avançada II (UFG).', '',
         f'- Duração: **{fmt_t(total)}** (1920×1080, 30 fps, MP4)',
         '- Narração: voz neural pt-BR (Francisca, Microsoft Edge TTS), com legendas na tela',
         '- Fonte única do conteúdo: `Resumo_CPC31_CPC48.pdf` e `Exercicios_resolvidos_CPC31_CPC48.pdf`',
         '- Cores: azul-escuro (#123a63) nos títulos, verde nas respostas, laranja nos alertas', '']
    chs = [(sc.offset, sc.chapter) for sc in SCENES if sc.chapter]
    L += ['## Capítulos', '']
    L += [f'- `{fmt_t(t)}` {name}' for t, name in chs]
    L.append('')
    for sc in SCENES:
        if sc.kind == 'card' and sc.chapter:
            L += ['---', '', f'## `{fmt_t(sc.offset)}` {sc.chapter}', '']
        elif sc.kind == 'card':
            L += [f'### `{fmt_t(sc.offset)}` Cartão final', '']
        else:
            if sc.chapter:
                L += ['---', '', f'## {sc.chapter}', '']
            L += [f'### `{fmt_t(sc.offset)}` {sc.title}', '']
        if sc.desc:
            L += [f'*Na tela:* {sc.desc}', '']
        for bt in sc.beats:
            if bt.sub:
                L.append('> ' + E.strip_markup(bt.sub))
                L.append('>')
            elif bt.pause:
                L.append(f'> *[pausa de {bt.pause:.0f} segundos, com contagem regressiva na tela]*')
                L.append('>')
        if L[-1] == '>':
            L.pop()
        L.append('')
    L += ['---', '', '## Pontos de atenção: gabarito marcado × conta', '',
          'Os três avisos em laranja do vídeo, como estão no PDF de exercícios:', '',
          '- **CPC 31, nº 7 (FGV/SUS):** com 18 meses de depreciação, o menor valor é 12.500 (B, marcada pelo '
          'professor); contando junho/2023 a dezembro/2024 inclusive, são 19 meses e o menor vira 12.300 (A).',
          '- **CPC 31, nº 8 (UFPR/FPMA):** o professor marcou B (descontinuadas = 200), mas 200 é o valor antes do IR; '
          'o item 33a pede valor único após os tributos (140). Pela conta, fecha a E.',
          '- **CPC 48, nº 16 (FGV/CVM 2024):** o professor marcou B (perda de 580 na DRE do ano 2). Pela conta '
          'acumulada, 580 é o saldo credor no BP e a perda do ano 2 na DRE é 2.780, então fecha a C.', '',
          'Nos três casos: vale confirmar com o professor qual leitura ele espera.', '']
    with open(OUT_MD, 'w') as f:
        f.write('\n'.join(L))


def render():
    global TOTAL
    import multiprocessing as mp
    TOTAL = timeline()
    print(f'duração total: {fmt_t(TOTAL)} ({TOTAL:.1f} s) · cenas: {len(SCENES)}')
    os.makedirs(SEG, exist_ok=True)
    write_md(TOTAL)
    wav = build_audio(TOTAL)
    chap = write_chapters(TOTAL)
    order = sorted(range(len(SCENES)), key=lambda i: -SCENES[i].nframes)
    ctx = mp.get_context('fork')
    with ctx.Pool(int(os.environ.get('JOBS', '4'))) as pool:
        for k, i in enumerate(pool.imap_unordered(render_one, order)):
            print(f'  cena {i:02d} pronta ({k + 1}/{len(SCENES)})', flush=True)
    lst = os.path.join(WORK, 'concat.txt')
    with open(lst, 'w') as f:
        for i in range(len(SCENES)):
            f.write(f"file '{os.path.join(SEG, f'{i:03d}.mp4')}'\n")
    vid = os.path.join(WORK, 'video_only.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid],
                   check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', wav, '-i', chap, '-map', '0:v', '-map', '1:a',
                    '-map_metadata', '2', '-map_chapters', '2', '-c:v', 'copy', '-af',
                    'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000',
                    '-movflags', '+faststart', '-shortest', OUT_MP4], check=True)
    print('ok:', OUT_MP4)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'render'
    if cmd == 'tts':
        run_tts()
    elif cmd == 'preview':
        preview()
    elif cmd == 'md':
        write_md(timeline())
    elif cmd == 'render':
        run_tts()
        render()
