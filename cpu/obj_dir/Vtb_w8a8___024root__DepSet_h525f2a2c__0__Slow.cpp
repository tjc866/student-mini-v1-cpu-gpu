// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8.h for the primary calling header

#include "Vtb_w8a8__pch.h"
#include "Vtb_w8a8___024root.h"

VL_ATTR_COLD void Vtb_w8a8___024root___eval_static__TOP(Vtb_w8a8___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8___024root___eval_static(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_static\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    Vtb_w8a8___024root___eval_static__TOP(vlSelf);
}

VL_ATTR_COLD void Vtb_w8a8___024root___eval_static__TOP(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_static__TOP\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.tb_w8a8__DOT__mismatches = 0U;
    vlSelfRef.tb_w8a8__DOT__checked = 0U;
}

VL_ATTR_COLD void Vtb_w8a8___024root___eval_final(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_final\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8___024root___dump_triggers__stl(Vtb_w8a8___024root* vlSelf);
#endif  // VL_DEBUG
VL_ATTR_COLD bool Vtb_w8a8___024root___eval_phase__stl(Vtb_w8a8___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8___024root___eval_settle(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_settle\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    IData/*31:0*/ __VstlIterCount;
    CData/*0:0*/ __VstlContinue;
    // Body
    __VstlIterCount = 0U;
    vlSelfRef.__VstlFirstIteration = 1U;
    __VstlContinue = 1U;
    while (__VstlContinue) {
        if (VL_UNLIKELY((0x64U < __VstlIterCount))) {
#ifdef VL_DEBUG
            Vtb_w8a8___024root___dump_triggers__stl(vlSelf);
#endif
            VL_FATAL_MT("rtl/tb_w8a8.sv", 14, "", "Settle region did not converge.");
        }
        __VstlIterCount = ((IData)(1U) + __VstlIterCount);
        __VstlContinue = 0U;
        if (Vtb_w8a8___024root___eval_phase__stl(vlSelf)) {
            __VstlContinue = 1U;
        }
        vlSelfRef.__VstlFirstIteration = 0U;
    }
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8___024root___dump_triggers__stl(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___dump_triggers__stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VstlTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VstlTriggered.word(0U))) {
        VL_DBG_MSGF("         'stl' region trigger index 0 is active: Internal 'stl' trigger - first iteration\n");
    }
}
#endif  // VL_DEBUG

void Vtb_w8a8___024root___act_sequent__TOP__0(Vtb_w8a8___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8___024root___eval_stl(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VstlTriggered.word(0U))) {
        Vtb_w8a8___024root___act_sequent__TOP__0(vlSelf);
    }
}

VL_ATTR_COLD void Vtb_w8a8___024root___eval_triggers__stl(Vtb_w8a8___024root* vlSelf);

VL_ATTR_COLD bool Vtb_w8a8___024root___eval_phase__stl(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_phase__stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VstlExecute;
    // Body
    Vtb_w8a8___024root___eval_triggers__stl(vlSelf);
    __VstlExecute = vlSelfRef.__VstlTriggered.any();
    if (__VstlExecute) {
        Vtb_w8a8___024root___eval_stl(vlSelf);
    }
    return (__VstlExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8___024root___dump_triggers__act(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___dump_triggers__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VactTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 0 is active: @([true] __VdlySched.awaitingCurrentTime())\n");
    }
}
#endif  // VL_DEBUG

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8___024root___dump_triggers__nba(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___dump_triggers__nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VnbaTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 0 is active: @([true] __VdlySched.awaitingCurrentTime())\n");
    }
}
#endif  // VL_DEBUG

VL_ATTR_COLD void Vtb_w8a8___024root___ctor_var_reset(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___ctor_var_reset\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    for (int __Vi0 = 0; __Vi0 < 4741; ++__Vi0) {
        VL_RAND_RESET_W(128, vlSelf->tb_w8a8__DOT__vec[__Vi0]);
    }
    vlSelf->tb_w8a8__DOT__q511_value = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8__DOT__scale_bits = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8__DOT__q5_11 = VL_RAND_RESET_I(16);
    vlSelf->tb_w8a8__DOT__scale_valid = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8__DOT__rq_value = VL_RAND_RESET_Q(48);
    vlSelf->tb_w8a8__DOT__i8 = VL_RAND_RESET_I(8);
    vlSelf->tb_w8a8__DOT__invalid_scale = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8__DOT__mismatches = 0;
    vlSelf->tb_w8a8__DOT__checked = 0;
    vlSelf->tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value = VL_RAND_RESET_Q(64);
    vlSelf->tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op = VL_RAND_RESET_I(4);
    vlSelf->tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st = VL_RAND_RESET_I(4);
    vlSelf->tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want = VL_RAND_RESET_I(24);
    vlSelf->tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = VL_RAND_RESET_I(1);
    }
