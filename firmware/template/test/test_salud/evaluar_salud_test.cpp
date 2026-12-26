// test/test_salud/evaluar_salud_test.cpp
#include "salud/application/evaluar_salud.hpp"

#include <gtest/gtest.h>

#include <cstdint>

namespace {

class SistemaFalso final : public salud::domain::SistemaGateway {
public:
    SistemaFalso(std::uint64_t uptime, std::uint32_t heap) : uptime_{uptime}, heap_{heap} {}

    [[nodiscard]] std::uint64_t uptime_ms() const override { return uptime_; }
    [[nodiscard]] std::uint32_t heap_libre_bytes() const override { return heap_; }

private:
    std::uint64_t uptime_;
    std::uint32_t heap_;
};

}  // namespace

TEST(EvaluarSaludUseCase, CombinaLecturasDelSistemaConElMinimoPedido) {
    const SistemaFalso sistema{5000, 1024};
    const salud::application::EvaluarSaludUseCase caso{sistema};

    const auto estado = caso.execute({2048});

    EXPECT_EQ(estado.nivel, salud::domain::NivelSalud::Degradado);
    EXPECT_EQ(estado.uptime_ms, 5000U);
    EXPECT_EQ(estado.heap_libre_bytes, 1024U);
}
