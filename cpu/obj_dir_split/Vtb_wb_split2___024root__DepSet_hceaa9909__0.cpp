// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_wb_split2.h for the primary calling header

#include "Vtb_wb_split2__pch.h"
#include "Vtb_wb_split2___024root.h"

VlCoroutine Vtb_wb_split2___024root___eval_initial__TOP__Vtiming__0(Vtb_wb_split2___024root* vlSelf);
VlCoroutine Vtb_wb_split2___024root___eval_initial__TOP__Vtiming__1(Vtb_wb_split2___024root* vlSelf);

void Vtb_wb_split2___024root___eval_initial(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_initial\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    Vtb_wb_split2___024root___eval_initial__TOP__Vtiming__0(vlSelf);
    Vtb_wb_split2___024root___eval_initial__TOP__Vtiming__1(vlSelf);
    vlSelfRef.__Vtrigprevexpr___TOP__tb_wb_split2__DOT__clk__0 
        = vlSelfRef.tb_wb_split2__DOT__clk;
}

VL_INLINE_OPT VlCoroutine Vtb_wb_split2___024root___eval_initial__TOP__Vtiming__1(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_initial__TOP__Vtiming__1\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    while (1U) {
        co_await vlSelfRef.__VdlySched.delay(0x1388ULL, 
                                             nullptr, 
                                             "rtl/tb_wb_split2.sv", 
                                             8);
        vlSelfRef.tb_wb_split2__DOT__clk = (1U & (~ (IData)(vlSelfRef.tb_wb_split2__DOT__clk)));
    }
}

void Vtb_wb_split2___024root___act_comb__TOP__0(Vtb_wb_split2___024root* vlSelf);

void Vtb_wb_split2___024root___eval_act(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((7ULL & vlSelfRef.__VactTriggered.word(0U))) {
        Vtb_wb_split2___024root___act_comb__TOP__0(vlSelf);
    }
}

VL_INLINE_OPT void Vtb_wb_split2___024root___act_comb__TOP__0(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___act_comb__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.tb_wb_split2__DOT__a_cyc = ((0x10U != 
                                           (0x3fU & 
                                            (vlSelfRef.tb_wb_split2__DOT__m_adr 
                                             >> 0x18U))) 
                                          & (IData)(vlSelfRef.tb_wb_split2__DOT__m_cyc));
    vlSelfRef.tb_wb_split2__DOT__a_stb = ((0x10U != 
                                           (0x3fU & 
                                            (vlSelfRef.tb_wb_split2__DOT__m_adr 
                                             >> 0x18U))) 
                                          & (IData)(vlSelfRef.tb_wb_split2__DOT__m_stb));
    vlSelfRef.tb_wb_split2__DOT__b_cyc = ((IData)(vlSelfRef.tb_wb_split2__DOT__m_cyc) 
                                          & (0x10000000U 
                                             == (0x3f000000U 
                                                 & vlSelfRef.tb_wb_split2__DOT__m_adr)));
    vlSelfRef.tb_wb_split2__DOT__b_stb = ((IData)(vlSelfRef.tb_wb_split2__DOT__m_stb) 
                                          & (0x10000000U 
                                             == (0x3f000000U 
                                                 & vlSelfRef.tb_wb_split2__DOT__m_adr)));
    vlSelfRef.tb_wb_split2__DOT__m_rdat = ((0x10U == 
                                            (0x3fU 
                                             & (vlSelfRef.tb_wb_split2__DOT__m_adr 
                                                >> 0x18U)))
                                            ? (0xc0de0000U 
                                               | (0xffffU 
                                                  & vlSelfRef.tb_wb_split2__DOT__win))
                                            : vlSelfRef.tb_wb_split2__DOT__mem
                                           [(0x3fU 
                                             & (vlSelfRef.tb_wb_split2__DOT__m_adr 
                                                >> 2U))]);
}

void Vtb_wb_split2___024root___nba_sequent__TOP__0(Vtb_wb_split2___024root* vlSelf);

void Vtb_wb_split2___024root___eval_nba(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        Vtb_wb_split2___024root___nba_sequent__TOP__0(vlSelf);
    }
    if ((7ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        Vtb_wb_split2___024root___act_comb__TOP__0(vlSelf);
    }
}

VL_INLINE_OPT void Vtb_wb_split2___024root___nba_sequent__TOP__0(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___nba_sequent__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    IData/*31:0*/ __VdlyVal__tb_wb_split2__DOT__mem__v0;
    __VdlyVal__tb_wb_split2__DOT__mem__v0 = 0;
    CData/*5:0*/ __VdlyDim0__tb_wb_split2__DOT__mem__v0;
    __VdlyDim0__tb_wb_split2__DOT__mem__v0 = 0;
    CData/*0:0*/ __VdlySet__tb_wb_split2__DOT__mem__v0;
    __VdlySet__tb_wb_split2__DOT__mem__v0 = 0;
    // Body
    __VdlySet__tb_wb_split2__DOT__mem__v0 = 0U;
    if ((((IData)(vlSelfRef.tb_wb_split2__DOT__a_cyc) 
          & (IData)(vlSelfRef.tb_wb_split2__DOT__a_stb)) 
         & (IData)(vlSelfRef.tb_wb_split2__DOT__m_we))) {
        __VdlyVal__tb_wb_split2__DOT__mem__v0 = vlSelfRef.tb_wb_split2__DOT__m_wdat;
        __VdlyDim0__tb_wb_split2__DOT__mem__v0 = (0x3fU 
                                                  & (vlSelfRef.tb_wb_split2__DOT__m_adr 
                                                     >> 2U));
        __VdlySet__tb_wb_split2__DOT__mem__v0 = 1U;
    }
    if ((((IData)(vlSelfRef.tb_wb_split2__DOT__b_cyc) 
          & (IData)(vlSelfRef.tb_wb_split2__DOT__b_stb)) 
         & (IData)(vlSelfRef.tb_wb_split2__DOT__m_we))) {
        vlSelfRef.tb_wb_split2__DOT__win = vlSelfRef.tb_wb_split2__DOT__m_wdat;
    }
    if (__VdlySet__tb_wb_split2__DOT__mem__v0) {
        vlSelfRef.tb_wb_split2__DOT__mem[__VdlyDim0__tb_wb_split2__DOT__mem__v0] 
            = __VdlyVal__tb_wb_split2__DOT__mem__v0;
    }
}

void Vtb_wb_split2___024root___timing_resume(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___timing_resume\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((2ULL & vlSelfRef.__VactTriggered.word(0U))) {
        vlSelfRef.__VtrigSched_h3025636c__0.resume(
                                                   "@(negedge tb_wb_split2.clk)");
    }
    if ((1ULL & vlSelfRef.__VactTriggered.word(0U))) {
        vlSelfRef.__VtrigSched_h302562ad__0.resume(
                                                   "@(posedge tb_wb_split2.clk)");
    }
    if ((4ULL & vlSelfRef.__VactTriggered.word(0U))) {
        vlSelfRef.__VdlySched.resume();
    }
}

void Vtb_wb_split2___024root___timing_commit(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___timing_commit\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((! (2ULL & vlSelfRef.__VactTriggered.word(0U)))) {
        vlSelfRef.__VtrigSched_h3025636c__0.commit(
                                                   "@(negedge tb_wb_split2.clk)");
    }
    if ((! (1ULL & vlSelfRef.__VactTriggered.word(0U)))) {
        vlSelfRef.__VtrigSched_h302562ad__0.commit(
                                                   "@(posedge tb_wb_split2.clk)");
    }
}

void Vtb_wb_split2___024root___eval_triggers__act(Vtb_wb_split2___024root* vlSelf);

bool Vtb_wb_split2___024root___eval_phase__act(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_phase__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    VlTriggerVec<3> __VpreTriggered;
    CData/*0:0*/ __VactExecute;
    // Body
    Vtb_wb_split2___024root___eval_triggers__act(vlSelf);
    Vtb_wb_split2___024root___timing_commit(vlSelf);
    __VactExecute = vlSelfRef.__VactTriggered.any();
    if (__VactExecute) {
        __VpreTriggered.andNot(vlSelfRef.__VactTriggered, vlSelfRef.__VnbaTriggered);
        vlSelfRef.__VnbaTriggered.thisOr(vlSelfRef.__VactTriggered);
        Vtb_wb_split2___024root___timing_resume(vlSelf);
        Vtb_wb_split2___024root___eval_act(vlSelf);
    }
    return (__VactExecute);
}

bool Vtb_wb_split2___024root___eval_phase__nba(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_phase__nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VnbaExecute;
    // Body
    __VnbaExecute = vlSelfRef.__VnbaTriggered.any();
    if (__VnbaExecute) {
        Vtb_wb_split2___024root___eval_nba(vlSelf);
        vlSelfRef.__VnbaTriggered.clear();
    }
    return (__VnbaExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_wb_split2___024root___dump_triggers__nba(Vtb_wb_split2___024root* vlSelf);
#endif  // VL_DEBUG
#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_wb_split2___024root___dump_triggers__act(Vtb_wb_split2___024root* vlSelf);
#endif  // VL_DEBUG

void Vtb_wb_split2___024root___eval(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    IData/*31:0*/ __VnbaIterCount;
    CData/*0:0*/ __VnbaContinue;
    // Body
    __VnbaIterCount = 0U;
    __VnbaContinue = 1U;
    while (__VnbaContinue) {
        if (VL_UNLIKELY((0x64U < __VnbaIterCount))) {
#ifdef VL_DEBUG
            Vtb_wb_split2___024root___dump_triggers__nba(vlSelf);
#endif
            VL_FATAL_MT("rtl/tb_wb_split2.sv", 5, "", "NBA region did not converge.");
        }
        __VnbaIterCount = ((IData)(1U) + __VnbaIterCount);
        __VnbaContinue = 0U;
        vlSelfRef.__VactIterCount = 0U;
        vlSelfRef.__VactContinue = 1U;
        while (vlSelfRef.__VactContinue) {
            if (VL_UNLIKELY((0x64U < vlSelfRef.__VactIterCount))) {
#ifdef VL_DEBUG
                Vtb_wb_split2___024root___dump_triggers__act(vlSelf);
#endif
                VL_FATAL_MT("rtl/tb_wb_split2.sv", 5, "", "Active region did not converge.");
            }
            vlSelfRef.__VactIterCount = ((IData)(1U) 
                                         + vlSelfRef.__VactIterCount);
            vlSelfRef.__VactContinue = 0U;
            if (Vtb_wb_split2___024root___eval_phase__act(vlSelf)) {
                vlSelfRef.__VactContinue = 1U;
            }
        }
        if (Vtb_wb_split2___024root___eval_phase__nba(vlSelf)) {
            __VnbaContinue = 1U;
        }
    }
}

#ifdef VL_DEBUG
void Vtb_wb_split2___024root___eval_debug_assertions(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_debug_assertions\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}
#endif  // VL_DEBUG
