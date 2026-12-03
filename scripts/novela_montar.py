#!/usr/bin/env python3
"""Monta um capítulo da novelinha do Kiko em 9:16 (workflow novela-montar.yml).

Uso: python3 scripts/novela_montar.py <cap> <pasta das falas> <pasta dos clipes>
Para cada plano de kenji/<cap>/planos.json: o clipe do Wan (<plano>.mp4) com a fala de mesmo prefixo (<plano-prefixo>-*-t1.wav),
esticando o último quadro se a fala for mais longa, e a legenda queimada na parte de baixo. Saída: novela/<cap>/<cap>.mp4
"""
import json, subprocess, sys, textwrap
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTE = RAIZ / 'public' / 'fontes' / 'lilita.ttf'


def dur(arq):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(arq)],
                                capture_output=True, text=True, check=True).stdout)


def achar(pasta, padrao):
    achados = sorted(Path(pasta).rglob(padrao))
    return achados[0] if achados else None


def main():
    cap, falas, clipes = sys.argv[1], sys.argv[2], sys.argv[3]
    base = RAIZ / 'kenji' / cap
    planos = list(json.loads((base / 'planos.json').read_text())['planos'])
    textos = {f['id']: f['texto'] for f in json.loads((base / 'falas.json').read_text())['falas']}
    pausas = {f['id']: f.get('pausa', 0) for f in json.loads((base / 'falas.json').read_text())['falas']}
    saida = RAIZ / 'novela' / cap
    saida.mkdir(parents=True, exist_ok=True)
    partes = []
    for i, p in enumerate(planos):
        clipe = achar(clipes, f'{p}*.mp4')
        prefixo = p.split('-')[0]
        fid = next((k for k in textos if k.startswith(prefixo)), None)
        voz = achar(falas, f'{fid}-t1.wav') if fid else None
        assert clipe, f'sem clipe para {p}'
        d_voz = dur(voz) if voz else 0
        # pausa: tempo extra depois da fala (a criança responde à pergunta do Kiko)
        alvo = max(dur(clipe), d_voz + 0.6 + pausas.get(fid, 0))
        # legenda em até 3 linhas curtas (arquivo de texto: evita escapar pontuação no filtro)
        legenda = saida / f'legenda{i}.txt'
        legenda.write_text('\n'.join(textwrap.wrap(textos.get(fid, '') or '', 24)))
        filtro = (f"[0:v]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,tpad=stop_mode=clone:stop_duration={alvo},"
                  f"trim=duration={alvo},setpts=PTS-STARTPTS,"
                  f"drawtext=fontfile={FONTE}:textfile={legenda}:fontsize=50:fontcolor=white:borderw=7:bordercolor=0x24124f:"
                  f"x=(w-tw)/2:y=h*0.74:line_spacing=10:fix_bounds=1[v]")
        args = ['ffmpeg', '-v', 'error', '-y', '-i', str(clipe)]
        if voz:
            args += ['-i', str(voz)]
            filtro += f";[1:a]adelay=200:all=1,apad,atrim=duration={alvo},aresample=44100,loudnorm=I=-16:TP=-1.5[a]"
        else:
            args += ['-f', 'lavfi', '-t', str(alvo), '-i', 'anullsrc=r=44100:cl=mono']
            filtro += ';[1:a]acopy[a]'
        parte = saida / f'parte{i}.mp4'
        subprocess.run(args + ['-filter_complex', filtro, '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-crf', '20',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', str(parte)], check=True)
        partes.append(parte)
    lista = saida / 'lista.txt'
    lista.write_text(''.join(f"file '{p.name}'\n" for p in partes))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lista), '-c', 'copy', '-movflags', '+faststart',
                    str(saida / f'{cap}.mp4')], check=True)
    for p in partes: p.unlink()
    for t in saida.glob('legenda*.txt'): t.unlink()
    lista.unlink()
    print(saida / f'{cap}.mp4')


if __name__ == '__main__':
    main()
