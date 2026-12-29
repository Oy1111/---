# kør i ROD: MOTOR=.../template/lys/fedtstift bash maskealle.sh   (én proces pr. billede, ellers løber hukommelsen tør)
for n in svane yacht haand ski loeb dame venner moenter fisker hund skak kasse line telefon dronning; do [ -f pl/${n}_m.png ] || timeout 170 python3 "$MOTOR/maske.py" pl/${n}_f.jpg; done; [ -f ../fo/jet_m.png ] || python3 "$MOTOR/maske.py" ../fo/jet.jpg; echo SLUT
