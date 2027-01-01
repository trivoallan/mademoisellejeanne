# Installer Jeanne dans Antigravity

Antigravity est l'outil de Google qui fait travailler Gemini. Jeanne s'y installe aussi, à l'essai. Le chemin habituel reste [Claude](installer-jeanne.md).

Lisez d'abord [Avant d'installer](../explications/avant-d-installer.md). Dans Antigravity, ce que Jeanne lit passe par les serveurs de Google, et non par ceux d'Anthropic.

> [!NOTE]
> Seul le Mac a été essayé : n'installez pas Jeanne dans Antigravity sur un autre système pour l'instant. Le mode `live` n'y a pas encore servi.

## Ce qu'il vous faut

- un Mac, avec Antigravity ;
- un compte Google.

Deux personnes ont essayé l'installation le 1er janvier 2027 :

- avec Google AI Plus, elle est allée au bout, et un passage à blanc aussi. Il restait ensuite 94 % de la limite affichée ;
- avec un compte gratuit, la limite de la semaine s'est épuisée pendant l'installation, après d'autres essais le même jour.

## 1. Couper la télémétrie

Dans *Paramètres > Compte*, coupez la télémétrie.

> [!WARNING]
> Sinon, des relecteurs de Google peuvent voir vos échanges, donc vos mails. Google n'a pas précisé tout ce que ce réglage arrête.

## 2. Brancher Google

Dans *Plug-ins*, installez ceux de Google : Gmail, Agenda, Drive, Docs et Sheets.

## 3. Bloquer les commandes dangereuses

Ajoutez [ces cinq règles](../reference/modes-et-garde-fou.md#dans-antigravity) dans les autorisations d'Antigravity. Elles valent pour toutes vos conversations.

## 4. Ajouter le plugin

Dans le Terminal, lancez :

```text
agy plugin install https://github.com/trivoallan/mademoisellejeanne
```

## 5. Installer Jeanne

Ouvrez une conversation neuve et demandez « installe mademoisellejeanne ». Jeanne commence à blanc : rien ne change dans vos mails.

Google refuse parfois d'écrire dans Drive. Jeanne vous demande alors de créer un dossier vous-même et de coller son lien.

## Voir aussi

- [Installer Jeanne dans Claude](installer-jeanne.md)
- [Modes et garde-fou](../reference/modes-et-garde-fou.md)
- [Accueil](../../README.md)
