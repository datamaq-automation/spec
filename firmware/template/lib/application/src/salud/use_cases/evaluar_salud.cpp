// lib/application/src/salud/use_cases/evaluar_salud.cpp
#include "application/salud/use_cases/evaluar_salud.hpp"

namespace application::salud {

domain::salud::EstadoSalud EvaluarSaludUseCase::execute(const EvaluarSaludRequest& request) const {
    return domain::salud::evaluar_estado(sistema_.uptime_ms(), sistema_.heap_libre_bytes(),
                                         request.heap_minimo_bytes);
}

}  // namespace application::salud
