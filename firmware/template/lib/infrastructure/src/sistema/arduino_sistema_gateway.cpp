// lib/infrastructure/src/sistema/arduino_sistema_gateway.cpp
#include "infrastructure/sistema/arduino_sistema_gateway.hpp"

#include <Arduino.h>

namespace infrastructure::sistema {

std::uint64_t ArduinoSistemaGateway::uptime_ms() const {
    // millis() vuelve a cero a los 49 días; este contador de 64 bits no.
    return static_cast<std::uint64_t>(esp_timer_get_time()) / 1000U;
}

std::uint32_t ArduinoSistemaGateway::heap_libre_bytes() const {
    return ESP.getFreeHeap();
}

}  // namespace infrastructure::sistema
