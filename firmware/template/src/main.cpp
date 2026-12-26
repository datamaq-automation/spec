// src/main.cpp
// Raíz de composición: crea los objetos, los conecta y reparte el tiempo entre las actividades.

#include <Arduino.h>

#include "config.hpp"
#include "placa/arduino_sistema_gateway.hpp"
#include "salud/adapters/salud_presenter.hpp"
#include "salud/application/evaluar_salud.hpp"

namespace {

placa::ArduinoSistemaGateway sistema;
salud::application::EvaluarSaludUseCase evaluar_salud{sistema};

void reportar_salud() {
    salud::adapters::BufferJson buffer{};
    const auto estado = evaluar_salud.execute({config::kHeapMinimoBytes});
    if (const auto json = salud::adapters::formatear_json(estado, buffer)) {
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
