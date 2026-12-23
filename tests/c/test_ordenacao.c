/* uso: test_ordenacao <algoritmo> <vetor|lista> */
#include <string.h>
#include "bench.h"
#include "check.h"

typedef struct { const char *nome; void (*v)(Restaurante *, size_t); void (*l)(Lista *); bool estavel; } Alg;
static const Alg ALGS[] = {
    {"bubble", bubble_vetor, bubble_lista, true},
    {"insertion", insertion_vetor, insertion_lista, true},
    {"selection", selection_vetor, selection_lista, false},
    {"quick", quick_vetor, quick_lista, false},
    {"merge", merge_vetor, merge_lista, true},
};

static void caso(const Alg *a, bool usa_lista, const int *tempos, size_t n) {
    Restaurante v[64];
    bool visto[64] = {false};
    for (size_t i = 0; i < n; i++) v[i] = (Restaurante){(int)i, tempos[i], 0, 0};

    if (usa_lista) {
        Lista l;
        lista_inicializa(&l);
        for (size_t i = 0; i < n; i++) CHECK(lista_insere(&l, v[i]));
        a->l(&l);
        size_t k = 0;
        for (No *p = l.inicio; p; p = p->prox) { CHECK(k < n); v[k++] = p->dado; }
        CHECK(k == n && l.tamanho == n);
        lista_libera(&l);
    } else {
        a->v(v, n);
    }

    for (size_t i = 0; i < n; i++) {
        CHECK(v[i].id >= 0 && (size_t)v[i].id < n && !visto[v[i].id]);
        visto[v[i].id] = true;
        CHECK(v[i].tempo == tempos[v[i].id]);
        if (i) {
            CHECK(v[i - 1].tempo <= v[i].tempo);
            if (a->estavel && v[i - 1].tempo == v[i].tempo) CHECK(v[i - 1].id < v[i].id);
        }
    }
}

int main(int argc, char **argv) {
    CHECK(argc == 3);
    const Alg *a = NULL;
    for (size_t i = 0; i < sizeof ALGS / sizeof *ALGS; i++)
        if (strcmp(argv[1], ALGS[i].nome) == 0) a = &ALGS[i];
    CHECK(a);
    bool lista = strcmp(argv[2], "lista") == 0;
    definir_criterio("tempo");

    int um[] = {5}, dois[] = {2, 1}, asc[] = {1, 2, 3, 4, 5}, desc[] = {5, 4, 3, 2, 1};
    int rep[] = {3, 1, 3, 2, 1, 3}, iguais[] = {7, 7, 7, 7};
    caso(a, lista, um, 0);
    caso(a, lista, um, 1);
    caso(a, lista, dois, 2);
    caso(a, lista, asc, 5);
    caso(a, lista, desc, 5);
    caso(a, lista, rep, 6);
    caso(a, lista, iguais, 4);
    return 0;
}
