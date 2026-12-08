// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8_mmio.h for the primary calling header

#include "Vtb_w8a8_mmio__pch.h"
#include "Vtb_w8a8_mmio___024root.h"

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_static__TOP(Vtb_w8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_static(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_static\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    Vtb_w8a8_mmio___024root___eval_static__TOP(vlSelf);
}

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_static__TOP(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_static__TOP\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.tb_w8a8_mmio__DOT__clk = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__rst_n = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__mismatches = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__checked = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__skipped = 0U;
}

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_final(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_final\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__stl(Vtb_w8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
VL_ATTR_COLD bool Vtb_w8a8_mmio___024root___eval_phase__stl(Vtb_w8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_settle(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_settle\n"); );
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
            Vtb_w8a8_mmio___024root___dump_triggers__stl(vlSelf);
#endif
            VL_FATAL_MT("rtl/tb_w8a8_mmio.sv", 8, "", "Settle region did not converge.");
        }
        __VstlIterCount = ((IData)(1U) + __VstlIterCount);
        __VstlContinue = 0U;
        if (Vtb_w8a8_mmio___024root___eval_phase__stl(vlSelf)) {
            __VstlContinue = 1U;
        }
        vlSelfRef.__VstlFirstIteration = 0U;
    }
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__stl(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___dump_triggers__stl\n"); );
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

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___stl_sequent__TOP__0(Vtb_w8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_stl(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VstlTriggered.word(0U))) {
        Vtb_w8a8_mmio___024root___stl_sequent__TOP__0(vlSelf);
    }
}

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___stl_sequent__TOP__0(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___stl_sequent__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    QData/*47:0*/ tb_w8a8_mmio__DOT__dut__DOT__value48;
    tb_w8a8_mmio__DOT__dut__DOT__value48 = 0;
    CData/*7:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__exponent;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__exponent = 0;
    IData/*23:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__significand;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__significand = 0;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__magnitude;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__magnitude = 0;
    QData/*55:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__product;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__product = 0;
    VlWide<3>/*95:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended;
    VL_ZERO_W(96, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended);
    VlWide<3>/*95:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient;
    VL_ZERO_W(96, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient);
    VlWide<3>/*95:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder;
    VL_ZERO_W(96, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder);
    VlWide<3>/*95:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half;
    VL_ZERO_W(96, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half);
    VlWide<3>/*95:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude;
    VL_ZERO_W(96, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude);
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift = 0;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift = 0;
    CData/*7:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__exponent;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__exponent = 0;
    IData/*23:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand = 0;
    QData/*47:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude = 0;
    VlWide<3>/*80:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator;
    VL_ZERO_W(81, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator);
    VlWide<3>/*80:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient;
    VL_ZERO_W(81, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient);
    VlWide<3>/*80:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder;
    VL_ZERO_W(81, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder);
    VlWide<3>/*80:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded;
    VL_ZERO_W(81, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded);
    VlWide<3>/*80:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide;
    VL_ZERO_W(81, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide);
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift = 0;
    VlWide<3>/*95:0*/ __Vtemp_2;
    VlWide<3>/*95:0*/ __Vtemp_3;
    VlWide<3>/*95:0*/ __Vtemp_4;
    VlWide<3>/*95:0*/ __Vtemp_5;
    VlWide<3>/*95:0*/ __Vtemp_9;
    VlWide<3>/*95:0*/ __Vtemp_11;
    VlWide<3>/*95:0*/ __Vtemp_14;
    VlWide<3>/*95:0*/ __Vtemp_15;
    VlWide<3>/*95:0*/ __Vtemp_17;
    VlWide<3>/*95:0*/ __Vtemp_19;
    VlWide<3>/*95:0*/ __Vtemp_20;
    VlWide<3>/*95:0*/ __Vtemp_21;
    VlWide<3>/*95:0*/ __Vtemp_22;
    VlWide<3>/*95:0*/ __Vtemp_24;
    VlWide<3>/*95:0*/ __Vtemp_25;
    VlWide<3>/*95:0*/ __Vtemp_26;
    VlWide<3>/*95:0*/ __Vtemp_27;
    VlWide<3>/*95:0*/ __Vtemp_28;
    // Body
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__wr = (((IData)(vlSelfRef.tb_w8a8_mmio__DOT__sel) 
                                                  & ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__cyc) 
                                                     & (IData)(vlSelfRef.tb_w8a8_mmio__DOT__stb))) 
                                                 & (IData)(vlSelfRef.tb_w8a8_mmio__DOT__we));
    vlSelfRef.tb_w8a8_mmio__DOT__rdat = ((8U & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                          ? 0U : ((4U 
                                                   & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                   ? 
                                                  ((2U 
                                                    & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                    ? 
                                                   ((1U 
                                                     & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                     ? 0U
                                                     : (IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__status_q))
                                                    : 
                                                   ((1U 
                                                     & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                     ? vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__result_q
                                                     : 0U))
                                                   : 
                                                  ((2U 
                                                    & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                    ? 
                                                   ((1U 
                                                     & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                     ? vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q
                                                     : vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q)
                                                    : 
                                                   ((1U 
                                                     & vlSelfRef.tb_w8a8_mmio__DOT__adr)
                                                     ? vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q
                                                     : vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__op_q))));
    tb_w8a8_mmio__DOT__dut__DOT__value48 = (((QData)((IData)(
                                                             (0xffffU 
                                                              & vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q))) 
                                             << 0x20U) 
                                            | (QData)((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q)));
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_valid 
        = ((~ ((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                >> 0x1fU) | (0xffU == (0xffU & (vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                                                >> 0x17U))))) 
           & ((0x37800000U <= vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q) 
              & (0x47800000U >= vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q)));
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__exponent 
        = (0xffU & (vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                    >> 0x17U));
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand 
        = (0x800000U | (0x7fffffU & vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q));
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__invalid_scale 
        = ((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
            >> 0x1fU) | ((((0U == (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__exponent)) 
                           | (0xffU == (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__exponent))) 
                          | (0x37800000U > vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q)) 
                         | (0x47800000U < vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q)));
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude 
        = (0xffffffffffffULL & ((1U & (IData)((tb_w8a8_mmio__DOT__dut__DOT__value48 
                                               >> 0x2fU)))
                                 ? (1ULL + (~ tb_w8a8_mmio__DOT__dut__DOT__value48))
                                 : tb_w8a8_mmio__DOT__dut__DOT__value48));
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[0U] 
        = tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[2U] = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__i8 = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift = 
        ((IData)(0x80U) - (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__exponent));
    if ((1U & (~ (IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__invalid_scale)))) {
        __Vtemp_2[0U] = (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude);
        __Vtemp_2[1U] = (IData)((tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude 
                                 >> 0x20U));
        __Vtemp_2[2U] = 0U;
        VL_SHIFTL_WWI(81,81,32, __Vtemp_3, __Vtemp_2, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift);
        __Vtemp_4[0U] = (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude);
        __Vtemp_4[1U] = (IData)((tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude 
                                 >> 0x20U));
        __Vtemp_4[2U] = 0U;
        VL_SHIFTR_WWI(81,81,32, __Vtemp_5, __Vtemp_4, 
                      (- tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift));
        if (VL_LTES_III(32, 0U, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift)) {
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[0U] 
                = __Vtemp_3[0U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[1U] 
                = __Vtemp_3[1U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[2U] 
                = (0x1ffffU & __Vtemp_3[2U]);
        } else {
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[0U] 
                = __Vtemp_5[0U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[1U] 
                = __Vtemp_5[1U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[2U] 
                = (0x1ffffU & __Vtemp_5[2U]);
        }
        VL_DIV_WWW(81, __Vtemp_9, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide);
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[0U] 
            = __Vtemp_9[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[1U] 
            = __Vtemp_9[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[2U] 
            = (0x1ffffU & __Vtemp_9[2U]);
        VL_MODDIV_WWW(81, __Vtemp_11, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide);
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[0U] 
            = __Vtemp_11[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[1U] 
            = __Vtemp_11[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[2U] 
            = (0x1ffffU & __Vtemp_11[2U]);
        VL_SHIFTL_WWI(81,81,32, __Vtemp_14, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder, 1U);
        __Vtemp_15[0U] = __Vtemp_14[0U];
        __Vtemp_15[1U] = __Vtemp_14[1U];
        __Vtemp_15[2U] = (0x1ffffU & __Vtemp_14[2U]);
        VL_SHIFTL_WWI(81,81,32, __Vtemp_17, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder, 1U);
        __Vtemp_19[0U] = (VL_GT_W(3, __Vtemp_15, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide) 
                          | ((0U == (((__Vtemp_17[0U] 
                                       ^ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[0U]) 
                                      | (__Vtemp_17[1U] 
                                         ^ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[1U])) 
                                     | ((0x1ffffU & 
                                         __Vtemp_17[2U]) 
                                        ^ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[2U]))) 
                             & tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[0U]));
        __Vtemp_19[1U] = 0U;
        __Vtemp_19[2U] = 0U;
        VL_ADD_W(3, __Vtemp_20, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient, __Vtemp_19);
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U] 
            = __Vtemp_20[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[1U] 
            = __Vtemp_20[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[2U] 
            = (0x1ffffU & __Vtemp_20[2U]);
        __Vtemp_21[0U] = 0x80U;
        __Vtemp_21[1U] = 0U;
        __Vtemp_21[2U] = 0U;
        __Vtemp_22[0U] = 0x7fU;
        __Vtemp_22[1U] = 0U;
        __Vtemp_22[2U] = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__i8 = 
            (0xffU & ((1U & (IData)((tb_w8a8_mmio__DOT__dut__DOT__value48 
                                     >> 0x2fU))) ? 
                      (VL_LTE_W(3, __Vtemp_21, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded)
                        ? 0x80U : (- tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U]))
                       : (VL_LT_W(3, __Vtemp_22, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded)
                           ? 0x7fU : tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U])));
    }
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__exponent 
        = (0xffU & (vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                    >> 0x17U));
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__significand 
        = (0x800000U | (0x7fffffU & vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q));
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__magnitude 
        = ((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q 
            >> 0x1fU) ? ((IData)(1U) + (~ vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q))
            : vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q);
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__product 
        = (0xffffffffffffffULL & ((QData)((IData)(tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__magnitude)) 
                                  * (QData)((IData)(tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__significand))));
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift 
        = tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__exponent;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift 
        = (tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift 
           - (IData)(0x8bU));
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended[0U] 
        = (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__product);
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended[1U] 
        = (IData)((tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__product 
                   >> 0x20U));
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half[2U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[1U] = 0U;
    tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[2U] = 0U;
    if ((1U & ((~ (IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_valid)) 
               | (0U == vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q)))) {
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U] = 0U;
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[1U] = 0U;
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[2U] = 0U;
    } else if (VL_LTES_III(32, 0U, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift)) {
        VL_SHIFTL_WWI(96,96,32, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift);
    } else {
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift 
            = (- tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__shift);
        VL_SHIFTR_WWI(96,96,32, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift);
        VL_SHIFTL_WWI(96,96,32, __Vtemp_24, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift);
        VL_SUB_W(3, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended, __Vtemp_24);
        __Vtemp_25[0U] = 1U;
        __Vtemp_25[1U] = 0U;
        __Vtemp_25[2U] = 0U;
        VL_SHIFTL_WWI(96,96,32, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half, __Vtemp_25, 
                      (tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift 
                       - (IData)(1U)));
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U] 
            = tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[1U] 
            = tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[2U] 
            = tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[2U];
        if ((VL_GT_W(3, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half) 
             | ((0U == (((tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder[0U] 
                          ^ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half[0U]) 
                         | (tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder[1U] 
                            ^ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half[1U])) 
                        | (tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder[2U] 
                           ^ tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half[2U]))) 
                & tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient[0U]))) {
            __Vtemp_26[0U] = 1U;
            __Vtemp_26[1U] = 0U;
            __Vtemp_26[2U] = 0U;
            VL_ADD_W(3, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude, __Vtemp_26, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient);
        }
    }
    __Vtemp_27[0U] = 0x8000U;
    __Vtemp_27[1U] = 0U;
    __Vtemp_27[2U] = 0U;
    __Vtemp_28[0U] = 0x7fffU;
    __Vtemp_28[1U] = 0U;
    __Vtemp_28[2U] = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__q5_11 = 
        ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_valid)
          ? (0xffffU & ((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q 
                         >> 0x1fU) ? (VL_LTE_W(3, __Vtemp_27, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude)
                                       ? 0x8000U : 
                                      (- tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U]))
                         : (VL_LTE_W(3, __Vtemp_28, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude)
                             ? 0x7fffU : tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U])))
          : 0U);
}

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_triggers__stl(Vtb_w8a8_mmio___024root* vlSelf);

VL_ATTR_COLD bool Vtb_w8a8_mmio___024root___eval_phase__stl(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_phase__stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VstlExecute;
    // Body
    Vtb_w8a8_mmio___024root___eval_triggers__stl(vlSelf);
    __VstlExecute = vlSelfRef.__VstlTriggered.any();
    if (__VstlExecute) {
        Vtb_w8a8_mmio___024root___eval_stl(vlSelf);
    }
    return (__VstlExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__act(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___dump_triggers__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VactTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 0 is active: @(posedge tb_w8a8_mmio.clk)\n");
    }
    if ((2ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 1 is active: @(negedge tb_w8a8_mmio.rst_n)\n");
    }
    if ((4ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 2 is active: @(negedge tb_w8a8_mmio.clk)\n");
    }
    if ((8ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 3 is active: @([true] __VdlySched.awaitingCurrentTime())\n");
    }
}
#endif  // VL_DEBUG

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__nba(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___dump_triggers__nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VnbaTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 0 is active: @(posedge tb_w8a8_mmio.clk)\n");
    }
    if ((2ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 1 is active: @(negedge tb_w8a8_mmio.rst_n)\n");
    }
    if ((4ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 2 is active: @(negedge tb_w8a8_mmio.clk)\n");
    }
    if ((8ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 3 is active: @([true] __VdlySched.awaitingCurrentTime())\n");
    }
}
#endif  // VL_DEBUG

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___ctor_var_reset(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___ctor_var_reset\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    for (int __Vi0 = 0; __Vi0 < 4741; ++__Vi0) {
        VL_RAND_RESET_W(128, vlSelf->tb_w8a8_mmio__DOT__vec[__Vi0]);
    }
    vlSelf->tb_w8a8_mmio__DOT__clk = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__rst_n = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__sel = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__cyc = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__stb = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__we = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__adr = VL_RAND_RESET_I(30);
    vlSelf->tb_w8a8_mmio__DOT__wdat = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__rdat = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__mismatches = 0;
    vlSelf->tb_w8a8_mmio__DOT__checked = 0;
    vlSelf->tb_w8a8_mmio__DOT__skipped = 0;
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value = VL_RAND_RESET_Q(64);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op = VL_RAND_RESET_I(4);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st = VL_RAND_RESET_I(4);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want = VL_RAND_RESET_I(24);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__res = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__sts = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__op_q = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__lo_q = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__hi_q = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__scale_q = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__result_q = VL_RAND_RESET_I(32);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__status_q = VL_RAND_RESET_I(2);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__q5_11 = VL_RAND_RESET_I(16);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__scale_valid = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__i8 = VL_RAND_RESET_I(8);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__invalid_scale = VL_RAND_RESET_I(1);
    vlSelf->tb_w8a8_mmio__DOT__dut__DOT__wr = VL_RAND_RESET_I(1);
    vlSelf->__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__clk__0 = VL_RAND_RESET_I(1);
    vlSelf->__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__rst_n__0 = VL_RAND_RESET_I(1);
}
