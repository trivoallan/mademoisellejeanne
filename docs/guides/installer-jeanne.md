# Accueillir Jeanne

Lisez d'abord [les risques à connaître](../explications/avant-d-installer.md).

## Ce qu'il vous faut

- avoir 18 ans, l'âge que demande Claude ;
- un compte Claude ;
- un compte Google ;
- un ordinateur, pour l'installation et le premier bonjour.

Un garde-fou refuse ce que Jeanne ne doit jamais faire, mais il ne tourne pas partout. Voyez [où il tourne](../reference/modes-et-garde-fou.md#où-il-tourne).

## 1. Brancher Gmail

Un connecteur ouvre à Claude un de vos comptes, comme Gmail.

Dans [les connecteurs de Claude](https://claude.ai/customize/connectors), branchez Gmail. Il suffit pour faire connaissance.

## 2. Ajouter le plugin

Un plugin apprend à Claude une façon de travailler : ici, celle de Jeanne. Une marketplace est l'adresse où Claude le trouve et cherche ses mises à jour.

1. Ouvrez [les réglages de Claude](https://claude.ai/customize), puis *Plugins*.
2. Choisissez d'ajouter une marketplace, depuis un dépôt.
3. Collez cette adresse, puis validez :

   ```text
   https://github.com/trivoallan/mademoisellejeanne
   ```

4. Dans la liste des plugins à découvrir, choisissez *Mademoiselle Jeanne* et ajoutez-le.

Jeanne apparaît alors parmi vos plugins.

Si vous ne vous servez que de Claude Code, lancez plutôt :

```text
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

## 3. Faire connaissance

Ouvrez une conversation neuve, et laissez-vous guider par [Votre premier bonjour](../tutoriel/premier-bonjour.md). Jeanne se présente, puis propose une chose à alléger tout de suite.

> **Jeanne :** « Un expéditeur ressort. Depuis que vous avez acheté ce petit secrétaire, un monsieur vous a écrit 43 fois pour le racheter, toujours plus cher. On commence par lui ? »
>
> **Vous :** « Oui. Je ne vends pas. »

Pour qu'elle suive aussi vos affaires et vos papiers, passez à [Votre premier topo](../tutoriel/premier-topo.md).

## Mettre à jour

Dans Claude, cherchez les mises à jour depuis *Personnaliser > Plugins*. Gardez une seule copie du plugin.

Un [zip](https://github.com/trivoallan/mademoisellejeanne/releases/latest) existe aussi, mais il faut l'importer de nouveau à chaque version.
