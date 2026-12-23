#include "bench.h"
#include "check.h"

int main(void) {
    Restaurante a = {0, 10, 500, 30}, b = {1, 20, 100, 50};
    definir_criterio("tempo");
    CHECK(comparar(&a, &b) < 0);
    CHECK(comparar(&a, &a) == 0);
    definir_criterio("frete");
    CHECK(comparar(&a, &b) > 0);
    definir_criterio("avaliacao"); /* maior nota primeiro */
    CHECK(comparar(&b, &a) < 0);
    zerar_comparacoes();
    CHECK(total_comparacoes() == 0);
    comparar(&a, &b);
    comparar(&a, &b);
    CHECK(total_comparacoes() == 2);
    return 0;
}
