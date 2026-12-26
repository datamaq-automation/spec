// test/test_salud/estado_salud_test.cpp
#include "domain/salud/estado_salud.hpp"

#include <gtest/gtest.h>

using domain::salud::evaluar_estado;
using domain::salud::NivelSalud;

TEST(EstadoSalud, HeapPorEncimaDelMinimoEsOk) {
    EXPECT_EQ(evaluar_estado(0, 101, 100).nivel, NivelSalud::Ok);
}

TEST(EstadoSalud, HeapIgualAlMinimoEsOk) {
    EXPECT_EQ(evaluar_estado(0, 100, 100).nivel, NivelSalud::Ok);
}

TEST(EstadoSalud, HeapPorDebajoDelMinimoEsDegradado) {
    EXPECT_EQ(evaluar_estado(0, 99, 100).nivel, NivelSalud::Degradado);
}
