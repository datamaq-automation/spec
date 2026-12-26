// test/test_salud/estado_salud_test.cpp
#include "salud/domain/estado_salud.hpp"

#include <gtest/gtest.h>

using salud::domain::evaluar_estado;
using salud::domain::NivelSalud;

TEST(EstadoSalud, HeapPorEncimaDelMinimoEsOk) {
    EXPECT_EQ(evaluar_estado(0, 101, 100).nivel, NivelSalud::Ok);
}

TEST(EstadoSalud, HeapIgualAlMinimoEsOk) {
    EXPECT_EQ(evaluar_estado(0, 100, 100).nivel, NivelSalud::Ok);
}

TEST(EstadoSalud, HeapPorDebajoDelMinimoEsDegradado) {
    EXPECT_EQ(evaluar_estado(0, 99, 100).nivel, NivelSalud::Degradado);
}
