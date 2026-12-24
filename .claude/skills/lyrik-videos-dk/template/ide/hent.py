"""Henter materialet til nr. 8 og 9 (ligger ikke i repoet). python3 hent.py
materiale/par/      106 billeder af "Design for Dreaming" (1956, Internet Archive, frit materiale) til Hun Er Varm
materiale/stormand.png   pressefoto af Tobias Rahim klippet fri, til Stor Mand. Fotoet tilhoerer fotografen og pladeselskabet"""
import glob, os, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); M = os.environ.get('MATERIALE', H + '/materiale/')
def par():
    os.makedirs(M + '/par', exist_ok=True); ca = os.environ.get('SSL_CERT_FILE'); u = 'https://archive.org/download/design-for-dreaming-1956/design-for-dreaming-1956-10mbps.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-tls_verify', '1', *(['-ca_file', ca] if ca else []), '-ss', '547.6', '-i', u, '-t', '4.4', '-an', '-q:v', '2', '-start_number', '0', M + '/par/%05d.jpg'], check=True); print(len(os.listdir(M + '/par')), 'filmbilleder')
def stormand(foto=None):
    R = H + '/../../stile/rapper.py'; d = tempfile.mkdtemp()
    if not foto: subprocess.run([sys.executable, R, 'Tobias Rahim', d], check=True); foto = sorted(glob.glob(d + '/**/foto-*.jpg', recursive=True))[0]; print('valgt:', foto, '- se kontaktarket i', d, 'og giv et andet foto med: python3 hent.py foto.jpg')
    subprocess.run([sys.executable, R, '--klip', foto], check=True); shutil.copy(os.path.splitext(foto)[0] + '_fri.png', M + '/stormand.png'); print('stormand.png er klar')
if __name__ == '__main__': os.makedirs(M, exist_ok=True); stormand(sys.argv[1]) if len(sys.argv) > 1 else (par(), stormand())
