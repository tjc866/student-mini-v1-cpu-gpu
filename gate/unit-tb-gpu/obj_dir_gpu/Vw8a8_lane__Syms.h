// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VW8A8_LANE__SYMS_H_
#define VERILATED_VW8A8_LANE__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vw8a8_lane.h"

// INCLUDE MODULE CLASSES
#include "Vw8a8_lane___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES)Vw8a8_lane__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vw8a8_lane* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vw8a8_lane___024root           TOP;

    // CONSTRUCTORS
    Vw8a8_lane__Syms(VerilatedContext* contextp, const char* namep, Vw8a8_lane* modelp);
    ~Vw8a8_lane__Syms();

    // METHODS
    const char* name() { return TOP.name(); }
};

#endif  // guard
