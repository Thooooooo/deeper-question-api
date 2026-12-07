#!/bin/sh
# One random question, then Vietnamese only, then a filtered list.
curl -s "https://game.dientuductho.com/api/question"; echo
curl -s "https://game.dientuductho.com/api/question?lang=vi&level=4,5"; echo
curl -s "https://game.dientuductho.com/api/questions?category=love&limit=5"; echo
