// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Model implementation (design independent parts)

#include "Vtb_w8a8_mmio__pch.h"

//============================================================
// Constructors

Vtb_w8a8_mmio::Vtb_w8a8_mmio(VerilatedContext* _vcontextp__, const char* _vcname__)
    : VerilatedModel{*_vcontextp__}
    , vlSymsp{new Vtb_w8a8_mmio__Syms(contextp(), _vcname__, this)}
    , rootp{&(vlSymsp->TOP)}
{
    // Register model with the context
    contextp()->addModel(this);
}

Vtb_w8a8_mmio::Vtb_w8a8_mmio(const char* _vcname__)
    : Vtb_w8a8_mmio(Verilated::threadContextp(), _vcname__)
{
}

//============================================================
// Destructor

Vtb_w8a8_mmio::~Vtb_w8a8_mmio() {
    delete vlSymsp;
}

//============================================================
// Evaluation function

#ifdef VL_DEBUG
void Vtb_w8a8_mmio___024root___eval_debug_assertions(Vtb_w8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
void Vtb_w8a8_mmio___024root___eval_static(Vtb_w8a8_mmio___024root* vlSelf);
void Vtb_w8a8_mmio___024root___eval_initial(Vtb_w8a8_mmio___024root* vlSelf);
void Vtb_w8a8_mmio___024root___eval_settle(Vtb_w8a8_mmio___024root* vlSelf);
void Vtb_w8a8_mmio___024root___eval(Vtb_w8a8_mmio___024root* vlSelf);

void Vtb_w8a8_mmio::eval_step() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Vtb_w8a8_mmio::eval_step\n"); );
#ifdef VL_DEBUG
    // Debug assertions
    Vtb_w8a8_mmio___024root___eval_debug_assertions(&(vlSymsp->TOP));
#endif  // VL_DEBUG
    vlSymsp->__Vm_deleter.deleteAll();
    if (VL_UNLIKELY(!vlSymsp->__Vm_didInit)) {
        vlSymsp->__Vm_didInit = true;
        VL_DEBUG_IF(VL_DBG_MSGF("+ Initial\n"););
        Vtb_w8a8_mmio___024root___eval_static(&(vlSymsp->TOP));
        Vtb_w8a8_mmio___024root___eval_initial(&(vlSymsp->TOP));
        Vtb_w8a8_mmio___024root___eval_settle(&(vlSymsp->TOP));
    }
    VL_DEBUG_IF(VL_DBG_MSGF("+ Eval\n"););
    Vtb_w8a8_mmio___024root___eval(&(vlSymsp->TOP));
    // Evaluate cleanup
    Verilated::endOfEval(vlSymsp->__Vm_evalMsgQp);
}

//============================================================
// Events and timing
bool Vtb_w8a8_mmio::eventsPending() { return !vlSymsp->TOP.__VdlySched.empty(); }

uint64_t Vtb_w8a8_mmio::nextTimeSlot() { return vlSymsp->TOP.__VdlySched.nextTimeSlot(); }

//============================================================
// Utilities

const char* Vtb_w8a8_mmio::name() const {
    return vlSymsp->name();
}

//============================================================
// Invoke final blocks

void Vtb_w8a8_mmio___024root___eval_final(Vtb_w8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8_mmio::final() {
    Vtb_w8a8_mmio___024root___eval_final(&(vlSymsp->TOP));
}

//============================================================
// Implementations of abstract methods from VerilatedModel

const char* Vtb_w8a8_mmio::hierName() const { return vlSymsp->name(); }
const char* Vtb_w8a8_mmio::modelName() const { return "Vtb_w8a8_mmio"; }
unsigned Vtb_w8a8_mmio::threads() const { return 1; }
void Vtb_w8a8_mmio::prepareClone() const { contextp()->prepareClone(); }
void Vtb_w8a8_mmio::atClone() const {
    contextp()->threadPoolpOnClone();
}
