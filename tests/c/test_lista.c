#include <string.h>
#include "bench.h"
#include "check.h"

int main(void) {
    Lista l;
    lista_inicializa(&l);
    CHECK(l.inicio == NULL && l.tamanho == 0);
    CHECK(!lista_remove(&l, 1));

    for (int i = 0; i < 3; i++)
        CHECK(lista_insere(&l, (Restaurante){i, 10 + i, 0, 0}));
    CHECK(l.tamanho == 3 && l.inicio->dado.id == 0);
    CHECK(lista_busca(&l, 2) && lista_busca(&l, 2)->dado.tempo == 12);
    CHECK(lista_busca(&l, 9) == NULL);

    char texto[128] = {0};
    FILE *f = tmpfile();
    CHECK(f);
    lista_imprime(&l, f);
    rewind(f);
    CHECK(fread(texto, 1, sizeof texto - 1, f) > 0);
    fclose(f);
    CHECK(strcmp(texto, "0 10 0 0\n1 11 0 0\n2 12 0 0\n") == 0);

    CHECK(lista_remove(&l, 1));  /* meio */
    CHECK(lista_remove(&l, 0));  /* inicio */
    CHECK(l.tamanho == 1 && l.inicio->dado.id == 2);
    CHECK(lista_remove(&l, 2));  /* unico */
    CHECK(l.inicio == NULL);

    CHECK(lista_insere(&l, (Restaurante){7, 1, 1, 1}));
    lista_libera(&l);
    CHECK(l.inicio == NULL && l.tamanho == 0);
    return 0;
}
