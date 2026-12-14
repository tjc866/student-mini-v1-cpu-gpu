// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Model implementation (design independent parts)

#include "Vw8a8_mmio__pch.h"

//============================================================
// Constructors

Vw8a8_mmio::Vw8a8_mmio(VerilatedContext* _vcontextp__, const char* _vcname__)
    : VerilatedModel{*_vcontextp__}
    , vlSymsp{new Vw8a8_mmio__Syms(contextp(), _vcname__, this)}
    , clk_i{vlSymsp->TOP.clk_i}
    , rst_ni{vlSymsp->TOP.rst_ni}
    , sel_i{vlSymsp->TOP.sel_i}
    , cyc_i{vlSymsp->TOP.cyc_i}
    , stb_i{vlSymsp->TOP.stb_i}
    , we_i{vlSymsp->TOP.we_i}
    , ack_o{vlSymsp->TOP.ack_o}
    , adr_i{vlSymsp->TOP.adr_i}
    , dat_i{vlSymsp->TOP.dat_i}
    , dat_o{vlSymsp->TOP.dat_o}
    , rootp{&(vlSymsp->TOP)}
{
    // Register model with the context
    contextp()->addModel(this);
}

Vw8a8_mmio::Vw8a8_mmio(const char* _vcname__)
    : Vw8a8_mmio(Verilated::threadContextp(), _vcname__)
{
}

//============================================================
// Destructor

Vw8a8_mmio::~Vw8a8_mmio() {
    delete vlSymsp;
}

//============================================================
// Evaluation function

#ifdef VL_DEBUG
void Vw8a8_mmio___024root___eval_debug_assertions(Vw8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
void Vw8a8_mmio___024root___eval_static(Vw8a8_mmio___024root* vlSelf);
void Vw8a8_mmio___024root___eval_initial(Vw8a8_mmio___024root* vlSelf);
void Vw8a8_mmio___024root___eval_settle(Vw8a8_mmio___024root* vlSelf);
void Vw8a8_mmio___024root___eval(Vw8a8_mmio___024root* vlSelf);

void Vw8a8_mmio::eval_step() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Vw8a8_mmio::eval_step\n"); );
#ifdef VL_DEBUG
    // Debug assertions
    Vw8a8_mmio___024root___eval_debug_assertions(&(vlSymsp->TOP));
#endif  // VL_DEBUG
    vlSymsp->__Vm_deleter.deleteAll();
    if (VL_UNLIKELY(!vlSymsp->__Vm_didInit)) {
        vlSymsp->__Vm_didInit = true;
        VL_DEBUG_IF(VL_DBG_MSGF("+ Initial\n"););
        Vw8a8_mmio___024root___eval_static(&(vlSymsp->TOP));
        Vw8a8_mmio___024root___eval_initial(&(vlSymsp->TOP));
        Vw8a8_mmio___024root___eval_settle(&(vlSymsp->TOP));
    }
    VL_DEBUG_IF(VL_DBG_MSGF("+ Eval\n"););
    Vw8a8_mmio___024root___eval(&(vlSymsp->TOP));
    // Evaluate cleanup
    Verilated::endOfEval(vlSymsp->__Vm_evalMsgQp);
}

//============================================================
// Events and timing
bool Vw8a8_mmio::eventsPending() { return false; }

uint64_t Vw8a8_mmio::nextTimeSlot() {
    VL_FATAL_MT(__FILE__, __LINE__, "", "No delays in the design");
    return 0;
}

//============================================================
// Utilities

const char* Vw8a8_mmio::name() const {
    return vlSymsp->name();
}

//============================================================
// Invoke final blocks

void Vw8a8_mmio___024root___eval_final(Vw8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vw8a8_mmio::final() {
    Vw8a8_mmio___024root___eval_final(&(vlSymsp->TOP));
}

//============================================================
// Implementations of abstract methods from VerilatedModel

const char* Vw8a8_mmio::hierName() const { return vlSymsp->name(); }
const char* Vw8a8_mmio::modelName() const { return "Vw8a8_mmio"; }
unsigned Vw8a8_mmio::threads() const { return 1; }
void Vw8a8_mmio::prepareClone() const { contextp()->prepareClone(); }
void Vw8a8_mmio::atClone() const {
    contextp()->threadPoolpOnClone();
}
