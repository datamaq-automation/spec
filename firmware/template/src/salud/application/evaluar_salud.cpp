// src/salud/application/evaluar_salud.cpp
#include "salud/application/evaluar_salud.hpp"

namespace salud::application {

domain::EstadoSalud EvaluarSaludUseCase::execute(const EvaluarSaludRequest& request) const {
    return domain::evaluar_estado(sistema_.uptime_ms(), sistema_.heap_libre_bytes(),
                                  request.heap_minimo_bytes);
}

}  // namespace salud::application
