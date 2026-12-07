16.0.2.0.5 (2026-12-07)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Resoldre el client del càrrec mitjançant hostes enllaçats a la reserva,
  inclosos els check-ins tancats, i reconèixer noms abreujats inequívocs.

16.0.2.0.4 (2026-12-07)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Assignar el contacte del registre de check-in que coincideix amb el nom de
  la reserva, també quan el check-in ja és tancat, per evitar tornar a demanar
  el client al TPV.

16.0.2.0.3 (2026-12-07)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Evitar que els diaris de sessió i de factures del TPV siguin diaris de
  factures simplificades del PMS. Afegir comprovacions a la configuració del
  TPV i de l'establiment, i filtrar aquests diaris als selectors.

16.0.2.0.2 (2026-10-07)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Creació automàtica de «Càrrec Hotel» per empresa en instal·lar o actualitzar,
  amb fraccionament activat i sense diari. Assignació manual als TPV.

16.0.2.0.0 (2026-10-06)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Inici del fork B10 Serveis.
* Correcció de l'elevació de permisos per context i dels dominis del loader.
* Validació dels càrrecs a reserves, mètodes de pagament i esborranys.
* Correcció de comptabilitat, impostos, exportació i quantitats del TPV.
* Proves de regressió aïllades i documentació de la revisió a REVIEW.md.
* Recàrrega de reserves en obrir el selector i sincronització de la cerca.
