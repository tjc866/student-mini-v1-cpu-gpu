// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Model implementation (design independent parts)

#include "Vw8a8_lane__pch.h"

//============================================================
// Constructors

Vw8a8_lane::Vw8a8_lane(VerilatedContext* _vcontextp__, const char* _vcname__)
    : VerilatedModel{*_vcontextp__}
    , vlSymsp{new Vw8a8_lane__Syms(contextp(), _vcname__, this)}
    , clk_i{vlSymsp->TOP.clk_i}
    , rst_ni{vlSymsp->TOP.rst_ni}
    , in_valid_i{vlSymsp->TOP.in_valid_i}
    , in_op_i{vlSymsp->TOP.in_op_i}
    , out_valid_o{vlSymsp->TOP.out_valid_o}
    , out_status_o{vlSymsp->TOP.out_status_o}
    , in_scale_i{vlSymsp->TOP.in_scale_i}
    , out_result_o{vlSymsp->TOP.out_result_o}
    , in_value_i{vlSymsp->TOP.in_value_i}
    , rootp{&(vlSymsp->TOP)}
{
    // Register model with the context
    contextp()->addModel(this);
}

Vw8a8_lane::Vw8a8_lane(const char* _vcname__)
    : Vw8a8_lane(Verilated::threadContextp(), _vcname__)
{
}

//============================================================
// Destructor

Vw8a8_lane::~Vw8a8_lane() {
    delete vlSymsp;
}

//============================================================
// Evaluation function

#ifdef VL_DEBUG
void Vw8a8_lane___024root___eval_debug_assertions(Vw8a8_lane___024root* vlSelf);
#endif  // VL_DEBUG
void Vw8a8_lane___024root___eval_static(Vw8a8_lane___024root* vlSelf);
void Vw8a8_lane___024root___eval_initial(Vw8a8_lane___024root* vlSelf);
void Vw8a8_lane___024root___eval_settle(Vw8a8_lane___024root* vlSelf);
void Vw8a8_lane___024root___eval(Vw8a8_lane___024root* vlSelf);

void Vw8a8_lane::eval_step() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Vw8a8_lane::eval_step\n"); );
#ifdef VL_DEBUG
    // Debug assertions
    Vw8a8_lane___024root___eval_debug_assertions(&(vlSymsp->TOP));
#endif  // VL_DEBUG
    vlSymsp->__Vm_deleter.deleteAll();
    if (VL_UNLIKELY(!vlSymsp->__Vm_didInit)) {
        vlSymsp->__Vm_didInit = true;
        VL_DEBUG_IF(VL_DBG_MSGF("+ Initial\n"););
        Vw8a8_lane___024root___eval_static(&(vlSymsp->TOP));
        Vw8a8_lane___024root___eval_initial(&(vlSymsp->TOP));
        Vw8a8_lane___024root___eval_settle(&(vlSymsp->TOP));
    }
    VL_DEBUG_IF(VL_DBG_MSGF("+ Eval\n"););
    Vw8a8_lane___024root___eval(&(vlSymsp->TOP));
    // Evaluate cleanup
    Verilated::endOfEval(vlSymsp->__Vm_evalMsgQp);
}

//============================================================
// Events and timing
bool Vw8a8_lane::eventsPending() { return false; }

uint64_t Vw8a8_lane::nextTimeSlot() {
    VL_FATAL_MT(__FILE__, __LINE__, "", "No delays in the design");
    return 0;
}

//============================================================
// Utilities

const char* Vw8a8_lane::name() const {
    return vlSymsp->name();
}

//============================================================
// Invoke final blocks

void Vw8a8_lane___024root___eval_final(Vw8a8_lane___024root* vlSelf);

VL_ATTR_COLD void Vw8a8_lane::final() {
    Vw8a8_lane___024root___eval_final(&(vlSymsp->TOP));
}

//============================================================
// Implementations of abstract methods from VerilatedModel

const char* Vw8a8_lane::hierName() const { return vlSymsp->name(); }
const char* Vw8a8_lane::modelName() const { return "Vw8a8_lane"; }
unsigned Vw8a8_lane::threads() const { return 1; }
void Vw8a8_lane::prepareClone() const { contextp()->prepareClone(); }
void Vw8a8_lane::atClone() const {
    contextp()->threadPoolpOnClone();
}
