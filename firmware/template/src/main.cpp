// src/main.cpp
// Raíz de composición: crea los objetos, los conecta y reparte el tiempo entre las actividades.

#include <Arduino.h>

#include "adapters/salud/presenters/salud_presenter.hpp"
#include "application/salud/use_cases/evaluar_salud.hpp"
#include "config.hpp"
#include "infrastructure/sistema/arduino_sistema_gateway.hpp"

namespace {

infrastructure::sistema::ArduinoSistemaGateway sistema;
application::salud::EvaluarSaludUseCase evaluar_salud{sistema};

void reportar_salud() {
    adapters::salud::BufferJson buffer{};
    const auto estado = evaluar_salud.execute({config::kHeapMinimoBytes});
    if (const auto json = adapters::salud::formatear_json(estado, buffer)) {
        Serial.write(json->data(), json->size());
        Serial.println();
    }
}

}  // namespace

void setup() {
    Serial.begin(config::kBaudios);
    enableLoopWDT();  // Si loop() se cuelga, el equipo se reinicia
}

void loop() {
    static std::uint32_t ultimo_reporte_ms = 0;
    const std::uint32_t ahora_ms = millis();
    // La resta sin signo sigue siendo correcta cuando millis() vuelve a cero
    if (ahora_ms - ultimo_reporte_ms >= config::kPeriodoSaludMs) {
        ultimo_reporte_ms = ahora_ms;
        reportar_salud();
    }
}
