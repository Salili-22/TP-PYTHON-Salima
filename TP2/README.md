## Question 5
J'ai essayé de mettre 850,5 pour le prix, ca a plante.
int() ne veut ni virgule ni point. Il faut mettre un entier, 850.
Si on veut des decimales, il faudrait float(), mais ici on travaille en francs, donc en entier.

## Question 6
Sans int() autour de la quantite, ca ne plante pas tout de suite.
input() donne toujours du texte. Ca plante apres, au moment du calcul,
parce qu'on ne peut pas multiplier un texte par un nombre comme ca.
L'erreur c'est TypeError.

