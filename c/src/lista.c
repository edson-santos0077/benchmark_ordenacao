#include "bench.h"

void lista_inicializa(Lista *l) { (void)l; }
bool lista_insere(Lista *l, Restaurante r) { (void)l; (void)r; return false; }
void lista_imprime(const Lista *l, FILE *saida) { (void)l; (void)saida; }
No *lista_busca(const Lista *l, int id) { (void)l; (void)id; return NULL; }
bool lista_remove(Lista *l, int id) { (void)l; (void)id; return false; }
void lista_libera(Lista *l) { (void)l; }
