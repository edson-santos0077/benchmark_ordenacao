#ifndef BENCH_H
#define BENCH_H
#include <stdbool.h>
#include <stddef.h>
#include <stdio.h>

#define MAX_N 100000

typedef struct { int id, tempo, frete, avaliacao; } Restaurante;
typedef struct No { Restaurante dado; struct No *prox; } No;
typedef struct { No *inicio; size_t tamanho; } Lista;

/* comparar.c: <0, 0 ou >0; cada chamada de comparar() conta 1 */
void definir_criterio(const char *criterio); /* tempo | frete | avaliacao */
void zerar_comparacoes(void);
unsigned long long total_comparacoes(void);
int comparar(const Restaurante *a, const Restaurante *b);

/* lista.c */
void lista_inicializa(Lista *l);
bool lista_insere(Lista *l, Restaurante r);            /* no fim */
void lista_imprime(const Lista *l, FILE *saida);       /* "id tempo frete avaliacao" */
No *lista_busca(const Lista *l, int id);               /* NULL se nao achar */
bool lista_remove(Lista *l, int id);
void lista_libera(Lista *l);

/* um arquivo por algoritmo */
void bubble_vetor(Restaurante *v, size_t n);
void bubble_lista(Lista *l);
void insertion_vetor(Restaurante *v, size_t n);
void insertion_lista(Lista *l);
void selection_vetor(Restaurante *v, size_t n);
void selection_lista(Lista *l);
void quick_vetor(Restaurante *v, size_t n);
void quick_lista(Lista *l);
void merge_vetor(Restaurante *v, size_t n);
void merge_lista(Lista *l);
#endif
