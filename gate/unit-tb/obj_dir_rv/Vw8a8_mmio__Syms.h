// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VW8A8_MMIO__SYMS_H_
#define VERILATED_VW8A8_MMIO__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vw8a8_mmio.h"

// INCLUDE MODULE CLASSES
#include "Vw8a8_mmio___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES)Vw8a8_mmio__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vw8a8_mmio* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vw8a8_mmio___024root           TOP;

    // CONSTRUCTORS
    Vw8a8_mmio__Syms(VerilatedContext* contextp, const char* namep, Vw8a8_mmio* modelp);
    ~Vw8a8_mmio__Syms();

    // METHODS
    const char* name() { return TOP.name(); }
};

#endif  // guard
