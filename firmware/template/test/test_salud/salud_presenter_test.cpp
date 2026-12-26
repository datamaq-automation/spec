// test/test_salud/salud_presenter_test.cpp
#include "salud/adapters/salud_presenter.hpp"

#include <gtest/gtest.h>

#include <cstdint>
#include <limits>

using salud::adapters::formatear_json;
using salud::domain::EstadoSalud;
using salud::domain::NivelSalud;

TEST(SaludPresenter, FormateaElEstadoComoJson) {
    salud::adapters::BufferJson buffer{};

    EXPECT_EQ(formatear_json(EstadoSalud{NivelSalud::Ok, 1500, 2048}, buffer),
              R"({"estado":"ok","uptime_ms":1500,"heap_libre":2048})");
}

TEST(SaludPresenter, ElPeorCasoEntraEnElBuffer) {
    salud::adapters::BufferJson buffer{};
    const EstadoSalud estado{NivelSalud::Degradado, std::numeric_limits<std::uint64_t>::max(),
                             std::numeric_limits<std::uint32_t>::max()};

    EXPECT_TRUE(formatear_json(estado, buffer).has_value());
}
