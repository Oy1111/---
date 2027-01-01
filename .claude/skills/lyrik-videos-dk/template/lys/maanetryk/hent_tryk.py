"""Henter de 23 rigtige træsnit og lægger maskerne klar: python3 hent_tryk.py ARBEJDSMAPPE   (ca. 30 MB, 1 minut)
Alle er frie (public domain / CC0) hos museet, der står ved dem. kvinde.jpg og kanal.jpg er lavet af matsuchi (kvinden klippet ud, og hullet malet til)."""
import sys, os, shutil, glob, subprocess
TRYK = [   # navn, kunstner og titel, museum og nummer, billede
    ('goyu2', 'Hiroshige, Goyu, ca. 1833-34', 'The Met 36957', 'https://images.metmuseum.org/CRDImages/as/original/DP122212.jpg'),
    ('vaagn', 'Yoshitoshi, Waking Up, 1888', 'The Met 72827', 'https://images.metmuseum.org/CRDImages/as/original/DP143381.jpg'),
    ('matsuchi', 'Hiroshige, Night View of Matsuchi Hill, 1857', 'Art Institute of Chicago 33999', 'https://www.artic.edu/iiif/2/76a9b01b-c3e0-abe4-a217-d7e4bd78b644/full/843,/0/default.jpg'),
    ('fyr', 'Hiroshige, Moon Pine, Ueno, 1857', 'Art Institute of Chicago 34325', 'https://www.artic.edu/iiif/2/bcf062c2-8733-7231-acc5-4fd866d4c0e6/full/843,/0/default.jpg'),
    ('blomme', 'Hiroshige, Red Plum Branch against the Summer Moon, 1840-tal', 'Art Institute of Chicago 47686', 'https://www.artic.edu/iiif/2/1a743f2c-c2a4-354c-4a53-22c0d129685e/full/843,/0/default.jpg'),
    ('harer', 'Hiroshige, Rabbits in moonlight, ca. 1850', 'Art Institute of Chicago 19013', 'https://www.artic.edu/iiif/2/12a5b95a-e8a1-6a4f-c3d7-8fe3eecea6da/full/843,/0/default.jpg'),
    ('gaes', 'Hiroshige, Moon (Snow, Moon, and Flower), 1800-tal', 'Art Institute of Chicago 47729', 'https://www.artic.edu/iiif/2/f6490afa-ed5e-545d-b310-bce8685adf16/full/843,/0/default.jpg'),
    ('krage', 'Kyosai, Full Moon with Crow on Plum Branch, 1880-tal', 'Cleveland 1930.203', 'https://openaccess-cdn.clevelandart.org/1930.203/1930.203_print.jpg'),
    ('ugle', 'Hiroshige, Small horned owl, 1830-tal', 'Art Institute of Chicago 47526', 'https://www.artic.edu/iiif/2/997dc4f5-3a37-5b64-3fa6-efce356ebe01/full/843,/0/default.jpg'),
    ('hannya', 'Hokusai, Laughing Demoness, 1831-32', 'Art Institute of Chicago 47411', 'https://www.artic.edu/iiif/2/6c474c5c-8acd-e41a-b78a-4e991dc96c64/full/843,/0/default.jpg'),
    ('raeve2', "Hiroshige, New Year's Eve Foxfires, 1857", 'The Met 56936', 'https://images.metmuseum.org/CRDImages/as/original/DP121555.jpg'),
    ('skyer', 'Kiyochika, Moonlight through Clouds off Haneda, tryk 1929', 'Art Institute of Chicago 53862', 'https://www.artic.edu/iiif/2/2c3cbd8c-1598-17d1-d162-642950e8cc2f/full/843,/0/default.jpg'),
    ('hotei', 'Yoshitoshi, Moon of Enlightenment, 1881', 'Art Institute of Chicago 102075', 'https://www.artic.edu/iiif/2/056f0ac8-d565-e3d2-beed-c35dc47617e0/full/843,/0/default.jpg'),
    ('fyrvaerk', 'Hiroshige, Fireworks at Ryogoku, 1858', 'Art Institute of Chicago 34150', 'https://www.artic.edu/iiif/2/f963d4f4-268e-a5df-757d-c63472a466bf/full/843,/0/default.jpg'),
    ('haar', 'Utamaro, Hairdresser, ca. 1798-99', 'Art Institute of Chicago 110744', 'https://www.artic.edu/iiif/2/c1a1b56f-9165-6728-6da9-128133048733/full/843,/0/default.jpg'),
    ('ansigt', 'Kuniyoshi, ansigter ridset paa en mur, ca. 1848-51', 'Art Institute of Chicago 149484', 'https://www.artic.edu/iiif/2/d5594308-4684-6b98-fdd1-08902b586c16/full/843,/0/default.jpg'),
    ('kuzunoha', 'Shunei, Dancer as Kuzunoha, ca. 1795', 'Cleveland 1921.350', 'https://openaccess-cdn.clevelandart.org/1921.350/1921.350_print.jpg'),
    ('danseraev', 'Ohara Koson, Dancing Fox, 1900-tal', 'Cleveland 2016.546', 'https://openaccess-cdn.clevelandart.org/2016.546/2016.546_print.jpg'),
    ('boelge', 'Hokusai, Great Wave, ca. 1830-32', 'The Met 45434', 'https://images.metmuseum.org/CRDImages/as/original/DP130155.jpg'),
    ('naruto', 'Hiroshige, Naruto Whirlpool, ca. 1853-55', 'The Met 53783', 'https://images.metmuseum.org/CRDImages/as/original/DP122165.jpg'),
    ('sekka', 'Sekka, Pine Beach, 1909-10', 'Art Institute of Chicago 127729', 'https://www.artic.edu/iiif/2/e29ab761-2da7-f2ae-85a7-0f6be42e95a3/full/843,/0/default.jpg'),
    ('graes', 'Sekka, Moon over Musashino, 1909-10', 'Art Institute of Chicago 127736', 'https://www.artic.edu/iiif/2/01fa56d9-63c4-6b6c-2fb9-73e87538e870/full/843,/0/default.jpg'),
    ('gotobei2', 'Shunei, Drunken Gotobei, ca. 1790', 'Art Institute of Chicago 32509', 'https://www.artic.edu/iiif/2/dc2ebd09-56f1-ef29-df4b-ce396b56555d/full/843,/0/default.jpg'),
]
if __name__ == '__main__':
    ud = sys.argv[1]; her = os.path.dirname(os.path.abspath(__file__)); [os.makedirs(f'{ud}/{x}', exist_ok=True) for x in ('raa', 'm', 'c', 'st')]
    for f in glob.glob(f'{her}/raa/*.jpg'): shutil.copy(f, f'{ud}/raa/')
    for f in glob.glob(f'{her}/masker/*.png'): shutil.copy(f, f'{ud}/m/')
    for n, t, m, url in TRYK:
        f = f'{ud}/raa/{n}.jpg'
        if not os.path.exists(f): subprocess.run(['curl', '-sSL', '-m', '90', '-A', 'python-client', '-o', f, url])        # -L: The Met sender videre til en anden server
        print(n, os.path.getsize(f) if os.path.exists(f) else 'MANGLER', '|', t, '|', m)
