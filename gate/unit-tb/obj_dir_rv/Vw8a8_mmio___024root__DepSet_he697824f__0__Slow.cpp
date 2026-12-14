// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vw8a8_mmio.h for the primary calling header

#include "Vw8a8_mmio__pch.h"
#include "Vw8a8_mmio___024root.h"

VL_ATTR_COLD void Vw8a8_mmio___024root___eval_static(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_static\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

VL_ATTR_COLD void Vw8a8_mmio___024root___eval_initial(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_initial\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__Vtrigprevexpr___TOP__clk_i__0 = vlSelfRef.clk_i;
    vlSelfRef.__Vtrigprevexpr___TOP__rst_ni__0 = vlSelfRef.rst_ni;
}

VL_ATTR_COLD void Vw8a8_mmio___024root___eval_final(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_final\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__stl(Vw8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
VL_ATTR_COLD bool Vw8a8_mmio___024root___eval_phase__stl(Vw8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vw8a8_mmio___024root___eval_settle(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_settle\n"); );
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
            Vw8a8_mmio___024root___dump_triggers__stl(vlSelf);
#endif
            VL_FATAL_MT("/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv", 21, "", "Settle region did not converge.");
        }
        __VstlIterCount = ((IData)(1U) + __VstlIterCount);
        __VstlContinue = 0U;
        if (Vw8a8_mmio___024root___eval_phase__stl(vlSelf)) {
            __VstlContinue = 1U;
        }
        vlSelfRef.__VstlFirstIteration = 0U;
    }
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__stl(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___dump_triggers__stl\n"); );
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

VL_ATTR_COLD void Vw8a8_mmio___024root___stl_sequent__TOP__0(Vw8a8_mmio___024root* vlSelf);

VL_ATTR_COLD void Vw8a8_mmio___024root___eval_stl(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VstlTriggered.word(0U))) {
        Vw8a8_mmio___024root___stl_sequent__TOP__0(vlSelf);
    }
}

VL_ATTR_COLD void Vw8a8_mmio___024root___stl_sequent__TOP__0(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___stl_sequent__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    QData/*47:0*/ w8a8_mmio__DOT__value48;
    w8a8_mmio__DOT__value48 = 0;
    SData/*15:0*/ w8a8_mmio__DOT__q5_11;
    w8a8_mmio__DOT__q5_11 = 0;
    CData/*7:0*/ w8a8_mmio__DOT__i8;
    w8a8_mmio__DOT__i8 = 0;
    CData/*7:0*/ w8a8_mmio__DOT__u_q511__DOT__exponent;
    w8a8_mmio__DOT__u_q511__DOT__exponent = 0;
    IData/*23:0*/ w8a8_mmio__DOT__u_q511__DOT__significand;
    w8a8_mmio__DOT__u_q511__DOT__significand = 0;
    IData/*31:0*/ w8a8_mmio__DOT__u_q511__DOT__magnitude;
    w8a8_mmio__DOT__u_q511__DOT__magnitude = 0;
    QData/*55:0*/ w8a8_mmio__DOT__u_q511__DOT__product;
    w8a8_mmio__DOT__u_q511__DOT__product = 0;
    VlWide<3>/*95:0*/ w8a8_mmio__DOT__u_q511__DOT__extended;
    VL_ZERO_W(96, w8a8_mmio__DOT__u_q511__DOT__extended);
    VlWide<3>/*95:0*/ w8a8_mmio__DOT__u_q511__DOT__quotient;
    VL_ZERO_W(96, w8a8_mmio__DOT__u_q511__DOT__quotient);
    VlWide<3>/*95:0*/ w8a8_mmio__DOT__u_q511__DOT__remainder;
    VL_ZERO_W(96, w8a8_mmio__DOT__u_q511__DOT__remainder);
    VlWide<3>/*95:0*/ w8a8_mmio__DOT__u_q511__DOT__half;
    VL_ZERO_W(96, w8a8_mmio__DOT__u_q511__DOT__half);
    VlWide<3>/*95:0*/ w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude;
    VL_ZERO_W(96, w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude);
    IData/*31:0*/ w8a8_mmio__DOT__u_q511__DOT__shift;
    w8a8_mmio__DOT__u_q511__DOT__shift = 0;
    IData/*31:0*/ w8a8_mmio__DOT__u_q511__DOT__right_shift;
    w8a8_mmio__DOT__u_q511__DOT__right_shift = 0;
    CData/*7:0*/ w8a8_mmio__DOT__u_rq__DOT__exponent;
    w8a8_mmio__DOT__u_rq__DOT__exponent = 0;
    IData/*23:0*/ w8a8_mmio__DOT__u_rq__DOT__significand;
    w8a8_mmio__DOT__u_rq__DOT__significand = 0;
    QData/*47:0*/ w8a8_mmio__DOT__u_rq__DOT__magnitude;
    w8a8_mmio__DOT__u_rq__DOT__magnitude = 0;
    VlWide<3>/*80:0*/ w8a8_mmio__DOT__u_rq__DOT__numerator;
    VL_ZERO_W(81, w8a8_mmio__DOT__u_rq__DOT__numerator);
    VlWide<3>/*80:0*/ w8a8_mmio__DOT__u_rq__DOT__quotient;
    VL_ZERO_W(81, w8a8_mmio__DOT__u_rq__DOT__quotient);
    VlWide<3>/*80:0*/ w8a8_mmio__DOT__u_rq__DOT__remainder;
    VL_ZERO_W(81, w8a8_mmio__DOT__u_rq__DOT__remainder);
    VlWide<3>/*80:0*/ w8a8_mmio__DOT__u_rq__DOT__rounded;
    VL_ZERO_W(81, w8a8_mmio__DOT__u_rq__DOT__rounded);
    VlWide<3>/*80:0*/ w8a8_mmio__DOT__u_rq__DOT__significand_wide;
    VL_ZERO_W(81, w8a8_mmio__DOT__u_rq__DOT__significand_wide);
    IData/*31:0*/ w8a8_mmio__DOT__u_rq__DOT__shift;
    w8a8_mmio__DOT__u_rq__DOT__shift = 0;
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
    vlSelfRef.ack_o = vlSelfRef.w8a8_mmio__DOT__ack_q;
    vlSelfRef.w8a8_mmio__DOT__wr = ((IData)(vlSelfRef.w8a8_mmio__DOT__ack_q) 
                                    & (IData)(vlSelfRef.w8a8_mmio__DOT__we_q));
    vlSelfRef.w8a8_mmio__DOT__req = ((IData)(vlSelfRef.cyc_i) 
                                     & ((IData)(vlSelfRef.sel_i) 
                                        & ((~ (IData)(vlSelfRef.w8a8_mmio__DOT__ack_q)) 
                                           & (IData)(vlSelfRef.stb_i))));
    vlSelfRef.w8a8_mmio__DOT__hi_misfit = ((vlSelfRef.w8a8_mmio__DOT__hi_q 
                                            >> 0x10U) 
                                           != (0xffffU 
                                               & (- (IData)(
                                                            (1U 
                                                             & (vlSelfRef.w8a8_mmio__DOT__hi_q 
                                                                >> 0xfU))))));
    w8a8_mmio__DOT__value48 = (((QData)((IData)((0xffffU 
                                                 & vlSelfRef.w8a8_mmio__DOT__hi_q))) 
                                << 0x20U) | (QData)((IData)(vlSelfRef.w8a8_mmio__DOT__lo_q)));
    vlSelfRef.w8a8_mmio__DOT__scale_valid = ((~ ((vlSelfRef.w8a8_mmio__DOT__scale_q 
                                                  >> 0x1fU) 
                                                 | (0xffU 
                                                    == 
                                                    (0xffU 
                                                     & (vlSelfRef.w8a8_mmio__DOT__scale_q 
                                                        >> 0x17U))))) 
                                             & ((0x37800000U 
                                                 <= vlSelfRef.w8a8_mmio__DOT__scale_q) 
                                                & (0x47800000U 
                                                   >= vlSelfRef.w8a8_mmio__DOT__scale_q)));
    w8a8_mmio__DOT__u_rq__DOT__exponent = (0xffU & 
                                           (vlSelfRef.w8a8_mmio__DOT__scale_q 
                                            >> 0x17U));
    w8a8_mmio__DOT__u_rq__DOT__significand = (0x800000U 
                                              | (0x7fffffU 
                                                 & vlSelfRef.w8a8_mmio__DOT__scale_q));
    vlSelfRef.w8a8_mmio__DOT__invalid_scale = ((vlSelfRef.w8a8_mmio__DOT__scale_q 
                                                >> 0x1fU) 
                                               | ((((0U 
                                                     == (IData)(w8a8_mmio__DOT__u_rq__DOT__exponent)) 
                                                    | (0xffU 
                                                       == (IData)(w8a8_mmio__DOT__u_rq__DOT__exponent))) 
                                                   | (0x37800000U 
                                                      > vlSelfRef.w8a8_mmio__DOT__scale_q)) 
                                                  | (0x47800000U 
                                                     < vlSelfRef.w8a8_mmio__DOT__scale_q)));
    w8a8_mmio__DOT__u_rq__DOT__magnitude = (0xffffffffffffULL 
                                            & ((1U 
                                                & (IData)(
                                                          (w8a8_mmio__DOT__value48 
                                                           >> 0x2fU)))
                                                ? (1ULL 
                                                   + 
                                                   (~ w8a8_mmio__DOT__value48))
                                                : w8a8_mmio__DOT__value48));
    w8a8_mmio__DOT__u_rq__DOT__significand_wide[0U] 
        = w8a8_mmio__DOT__u_rq__DOT__significand;
    w8a8_mmio__DOT__u_rq__DOT__significand_wide[1U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__significand_wide[2U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__numerator[0U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__numerator[1U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__numerator[2U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__quotient[0U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__quotient[1U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__quotient[2U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__remainder[0U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__remainder[1U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__remainder[2U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__rounded[0U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__rounded[1U] = 0U;
    w8a8_mmio__DOT__u_rq__DOT__rounded[2U] = 0U;
    w8a8_mmio__DOT__i8 = 0U;
    w8a8_mmio__DOT__u_rq__DOT__shift = ((IData)(0x80U) 
                                        - (IData)(w8a8_mmio__DOT__u_rq__DOT__exponent));
    if ((1U & (~ (IData)(vlSelfRef.w8a8_mmio__DOT__invalid_scale)))) {
        __Vtemp_2[0U] = (IData)(w8a8_mmio__DOT__u_rq__DOT__magnitude);
        __Vtemp_2[1U] = (IData)((w8a8_mmio__DOT__u_rq__DOT__magnitude 
                                 >> 0x20U));
        __Vtemp_2[2U] = 0U;
        VL_SHIFTL_WWI(81,81,32, __Vtemp_3, __Vtemp_2, w8a8_mmio__DOT__u_rq__DOT__shift);
        __Vtemp_4[0U] = (IData)(w8a8_mmio__DOT__u_rq__DOT__magnitude);
        __Vtemp_4[1U] = (IData)((w8a8_mmio__DOT__u_rq__DOT__magnitude 
                                 >> 0x20U));
        __Vtemp_4[2U] = 0U;
        VL_SHIFTR_WWI(81,81,32, __Vtemp_5, __Vtemp_4, 
                      (- w8a8_mmio__DOT__u_rq__DOT__shift));
        if (VL_LTES_III(32, 0U, w8a8_mmio__DOT__u_rq__DOT__shift)) {
            w8a8_mmio__DOT__u_rq__DOT__numerator[0U] 
                = __Vtemp_3[0U];
            w8a8_mmio__DOT__u_rq__DOT__numerator[1U] 
                = __Vtemp_3[1U];
            w8a8_mmio__DOT__u_rq__DOT__numerator[2U] 
                = (0x1ffffU & __Vtemp_3[2U]);
        } else {
            w8a8_mmio__DOT__u_rq__DOT__numerator[0U] 
                = __Vtemp_5[0U];
            w8a8_mmio__DOT__u_rq__DOT__numerator[1U] 
                = __Vtemp_5[1U];
            w8a8_mmio__DOT__u_rq__DOT__numerator[2U] 
                = (0x1ffffU & __Vtemp_5[2U]);
        }
        VL_DIV_WWW(81, __Vtemp_9, w8a8_mmio__DOT__u_rq__DOT__numerator, w8a8_mmio__DOT__u_rq__DOT__significand_wide);
        w8a8_mmio__DOT__u_rq__DOT__quotient[0U] = __Vtemp_9[0U];
        w8a8_mmio__DOT__u_rq__DOT__quotient[1U] = __Vtemp_9[1U];
        w8a8_mmio__DOT__u_rq__DOT__quotient[2U] = (0x1ffffU 
                                                   & __Vtemp_9[2U]);
        VL_MODDIV_WWW(81, __Vtemp_11, w8a8_mmio__DOT__u_rq__DOT__numerator, w8a8_mmio__DOT__u_rq__DOT__significand_wide);
        w8a8_mmio__DOT__u_rq__DOT__remainder[0U] = 
            __Vtemp_11[0U];
        w8a8_mmio__DOT__u_rq__DOT__remainder[1U] = 
            __Vtemp_11[1U];
        w8a8_mmio__DOT__u_rq__DOT__remainder[2U] = 
            (0x1ffffU & __Vtemp_11[2U]);
        VL_SHIFTL_WWI(81,81,32, __Vtemp_14, w8a8_mmio__DOT__u_rq__DOT__remainder, 1U);
        __Vtemp_15[0U] = __Vtemp_14[0U];
        __Vtemp_15[1U] = __Vtemp_14[1U];
        __Vtemp_15[2U] = (0x1ffffU & __Vtemp_14[2U]);
        VL_SHIFTL_WWI(81,81,32, __Vtemp_17, w8a8_mmio__DOT__u_rq__DOT__remainder, 1U);
        __Vtemp_19[0U] = (VL_GT_W(3, __Vtemp_15, w8a8_mmio__DOT__u_rq__DOT__significand_wide) 
                          | ((0U == (((__Vtemp_17[0U] 
                                       ^ w8a8_mmio__DOT__u_rq__DOT__significand_wide[0U]) 
                                      | (__Vtemp_17[1U] 
                                         ^ w8a8_mmio__DOT__u_rq__DOT__significand_wide[1U])) 
                                     | ((0x1ffffU & 
                                         __Vtemp_17[2U]) 
                                        ^ w8a8_mmio__DOT__u_rq__DOT__significand_wide[2U]))) 
                             & w8a8_mmio__DOT__u_rq__DOT__quotient[0U]));
        __Vtemp_19[1U] = 0U;
        __Vtemp_19[2U] = 0U;
        VL_ADD_W(3, __Vtemp_20, w8a8_mmio__DOT__u_rq__DOT__quotient, __Vtemp_19);
        w8a8_mmio__DOT__u_rq__DOT__rounded[0U] = __Vtemp_20[0U];
        w8a8_mmio__DOT__u_rq__DOT__rounded[1U] = __Vtemp_20[1U];
        w8a8_mmio__DOT__u_rq__DOT__rounded[2U] = (0x1ffffU 
                                                  & __Vtemp_20[2U]);
        __Vtemp_21[0U] = 0x80U;
        __Vtemp_21[1U] = 0U;
        __Vtemp_21[2U] = 0U;
        __Vtemp_22[0U] = 0x7fU;
        __Vtemp_22[1U] = 0U;
        __Vtemp_22[2U] = 0U;
        w8a8_mmio__DOT__i8 = (0xffU & ((1U & (IData)(
                                                     (w8a8_mmio__DOT__value48 
                                                      >> 0x2fU)))
                                        ? (VL_LTE_W(3, __Vtemp_21, w8a8_mmio__DOT__u_rq__DOT__rounded)
                                            ? 0x80U
                                            : (- w8a8_mmio__DOT__u_rq__DOT__rounded[0U]))
                                        : (VL_LT_W(3, __Vtemp_22, w8a8_mmio__DOT__u_rq__DOT__rounded)
                                            ? 0x7fU
                                            : w8a8_mmio__DOT__u_rq__DOT__rounded[0U])));
    }
    w8a8_mmio__DOT__u_q511__DOT__exponent = (0xffU 
                                             & (vlSelfRef.w8a8_mmio__DOT__scale_q 
                                                >> 0x17U));
    w8a8_mmio__DOT__u_q511__DOT__significand = (0x800000U 
                                                | (0x7fffffU 
                                                   & vlSelfRef.w8a8_mmio__DOT__scale_q));
    w8a8_mmio__DOT__u_q511__DOT__magnitude = ((vlSelfRef.w8a8_mmio__DOT__lo_q 
                                               >> 0x1fU)
                                               ? ((IData)(1U) 
                                                  + 
                                                  (~ vlSelfRef.w8a8_mmio__DOT__lo_q))
                                               : vlSelfRef.w8a8_mmio__DOT__lo_q);
    w8a8_mmio__DOT__u_q511__DOT__product = (0xffffffffffffffULL 
                                            & ((QData)((IData)(w8a8_mmio__DOT__u_q511__DOT__magnitude)) 
                                               * (QData)((IData)(w8a8_mmio__DOT__u_q511__DOT__significand))));
    w8a8_mmio__DOT__u_q511__DOT__shift = w8a8_mmio__DOT__u_q511__DOT__exponent;
    w8a8_mmio__DOT__u_q511__DOT__shift = (w8a8_mmio__DOT__u_q511__DOT__shift 
                                          - (IData)(0x8bU));
    w8a8_mmio__DOT__u_q511__DOT__right_shift = 0U;
    w8a8_mmio__DOT__u_q511__DOT__extended[0U] = (IData)(w8a8_mmio__DOT__u_q511__DOT__product);
    w8a8_mmio__DOT__u_q511__DOT__extended[1U] = (IData)(
                                                        (w8a8_mmio__DOT__u_q511__DOT__product 
                                                         >> 0x20U));
    w8a8_mmio__DOT__u_q511__DOT__extended[2U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__quotient[0U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__quotient[1U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__quotient[2U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__remainder[0U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__remainder[1U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__remainder[2U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__half[0U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__half[1U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__half[2U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[0U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[1U] = 0U;
    w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[2U] = 0U;
    if ((1U & ((~ (IData)(vlSelfRef.w8a8_mmio__DOT__scale_valid)) 
               | (0U == vlSelfRef.w8a8_mmio__DOT__lo_q)))) {
        w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[0U] = 0U;
        w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[1U] = 0U;
        w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[2U] = 0U;
    } else if (VL_LTES_III(32, 0U, w8a8_mmio__DOT__u_q511__DOT__shift)) {
        VL_SHIFTL_WWI(96,96,32, w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude, w8a8_mmio__DOT__u_q511__DOT__extended, w8a8_mmio__DOT__u_q511__DOT__shift);
    } else {
        w8a8_mmio__DOT__u_q511__DOT__right_shift = 
            (- w8a8_mmio__DOT__u_q511__DOT__shift);
        VL_SHIFTR_WWI(96,96,32, w8a8_mmio__DOT__u_q511__DOT__quotient, w8a8_mmio__DOT__u_q511__DOT__extended, w8a8_mmio__DOT__u_q511__DOT__right_shift);
        VL_SHIFTL_WWI(96,96,32, __Vtemp_24, w8a8_mmio__DOT__u_q511__DOT__quotient, w8a8_mmio__DOT__u_q511__DOT__right_shift);
        VL_SUB_W(3, w8a8_mmio__DOT__u_q511__DOT__remainder, w8a8_mmio__DOT__u_q511__DOT__extended, __Vtemp_24);
        __Vtemp_25[0U] = 1U;
        __Vtemp_25[1U] = 0U;
        __Vtemp_25[2U] = 0U;
        VL_SHIFTL_WWI(96,96,32, w8a8_mmio__DOT__u_q511__DOT__half, __Vtemp_25, 
                      (w8a8_mmio__DOT__u_q511__DOT__right_shift 
                       - (IData)(1U)));
        w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[0U] 
            = w8a8_mmio__DOT__u_q511__DOT__quotient[0U];
        w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[1U] 
            = w8a8_mmio__DOT__u_q511__DOT__quotient[1U];
        w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[2U] 
            = w8a8_mmio__DOT__u_q511__DOT__quotient[2U];
        if ((VL_GT_W(3, w8a8_mmio__DOT__u_q511__DOT__remainder, w8a8_mmio__DOT__u_q511__DOT__half) 
             | ((0U == (((w8a8_mmio__DOT__u_q511__DOT__remainder[0U] 
                          ^ w8a8_mmio__DOT__u_q511__DOT__half[0U]) 
                         | (w8a8_mmio__DOT__u_q511__DOT__remainder[1U] 
                            ^ w8a8_mmio__DOT__u_q511__DOT__half[1U])) 
                        | (w8a8_mmio__DOT__u_q511__DOT__remainder[2U] 
                           ^ w8a8_mmio__DOT__u_q511__DOT__half[2U]))) 
                & w8a8_mmio__DOT__u_q511__DOT__quotient[0U]))) {
            __Vtemp_26[0U] = 1U;
            __Vtemp_26[1U] = 0U;
            __Vtemp_26[2U] = 0U;
            VL_ADD_W(3, w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude, __Vtemp_26, w8a8_mmio__DOT__u_q511__DOT__quotient);
        }
    }
    __Vtemp_27[0U] = 0x8000U;
    __Vtemp_27[1U] = 0U;
    __Vtemp_27[2U] = 0U;
    __Vtemp_28[0U] = 0x7fffU;
    __Vtemp_28[1U] = 0U;
    __Vtemp_28[2U] = 0U;
    w8a8_mmio__DOT__q5_11 = ((IData)(vlSelfRef.w8a8_mmio__DOT__scale_valid)
                              ? (0xffffU & ((vlSelfRef.w8a8_mmio__DOT__lo_q 
                                             >> 0x1fU)
                                             ? (VL_LTE_W(3, __Vtemp_27, w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude)
                                                 ? 0x8000U
                                                 : 
                                                (- 
                                                 w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[0U]))
                                             : (VL_LTE_W(3, __Vtemp_28, w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude)
                                                 ? 0x7fffU
                                                 : 
                                                w8a8_mmio__DOT__u_q511__DOT__rounded_magnitude[0U])))
                              : 0U);
    vlSelfRef.dat_o = ((8U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                        ? 0U : ((4U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                 ? ((2U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                     ? ((1U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                         ? 0U : (IData)(vlSelfRef.w8a8_mmio__DOT__status_q))
                                     : ((1U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                         ? ((1U & vlSelfRef.w8a8_mmio__DOT__op_q)
                                             ? ((IData)(vlSelfRef.w8a8_mmio__DOT__invalid_scale)
                                                 ? 0x80000000U
                                                 : 
                                                ((IData)(vlSelfRef.w8a8_mmio__DOT__hi_misfit)
                                                  ? 0x80000001U
                                                  : 
                                                 (((- (IData)(
                                                              (1U 
                                                               & ((IData)(w8a8_mmio__DOT__i8) 
                                                                  >> 7U)))) 
                                                   << 8U) 
                                                  | (IData)(w8a8_mmio__DOT__i8))))
                                             : ((IData)(vlSelfRef.w8a8_mmio__DOT__scale_valid)
                                                 ? 
                                                (((- (IData)(
                                                             (1U 
                                                              & ((IData)(w8a8_mmio__DOT__q5_11) 
                                                                 >> 0xfU)))) 
                                                  << 0x10U) 
                                                 | (IData)(w8a8_mmio__DOT__q5_11))
                                                 : 0x80000000U))
                                         : 0U)) : (
                                                   (2U 
                                                    & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                                    ? 
                                                   ((1U 
                                                     & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                                     ? vlSelfRef.w8a8_mmio__DOT__scale_q
                                                     : vlSelfRef.w8a8_mmio__DOT__hi_q)
                                                    : 
                                                   ((1U 
                                                     & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))
                                                     ? vlSelfRef.w8a8_mmio__DOT__lo_q
                                                     : vlSelfRef.w8a8_mmio__DOT__op_q))));
}

VL_ATTR_COLD void Vw8a8_mmio___024root___eval_triggers__stl(Vw8a8_mmio___024root* vlSelf);

VL_ATTR_COLD bool Vw8a8_mmio___024root___eval_phase__stl(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_phase__stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VstlExecute;
    // Body
    Vw8a8_mmio___024root___eval_triggers__stl(vlSelf);
    __VstlExecute = vlSelfRef.__VstlTriggered.any();
    if (__VstlExecute) {
        Vw8a8_mmio___024root___eval_stl(vlSelf);
    }
    return (__VstlExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__ico(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___dump_triggers__ico\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VicoTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VicoTriggered.word(0U))) {
        VL_DBG_MSGF("         'ico' region trigger index 0 is active: Internal 'ico' trigger - first iteration\n");
    }
}
#endif  // VL_DEBUG

#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__act(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___dump_triggers__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VactTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 0 is active: @(posedge clk_i)\n");
    }
    if ((2ULL & vlSelfRef.__VactTriggered.word(0U))) {
        VL_DBG_MSGF("         'act' region trigger index 1 is active: @(negedge rst_ni)\n");
    }
}
#endif  // VL_DEBUG

#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__nba(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___dump_triggers__nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1U & (~ vlSelfRef.__VnbaTriggered.any()))) {
        VL_DBG_MSGF("         No triggers active\n");
    }
    if ((1ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 0 is active: @(posedge clk_i)\n");
    }
    if ((2ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        VL_DBG_MSGF("         'nba' region trigger index 1 is active: @(negedge rst_ni)\n");
    }
}
#endif  // VL_DEBUG

VL_ATTR_COLD void Vw8a8_mmio___024root___ctor_var_reset(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___ctor_var_reset\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelf->clk_i = VL_RAND_RESET_I(1);
    vlSelf->rst_ni = VL_RAND_RESET_I(1);
    vlSelf->sel_i = VL_RAND_RESET_I(1);
    vlSelf->cyc_i = VL_RAND_RESET_I(1);
    vlSelf->stb_i = VL_RAND_RESET_I(1);
    vlSelf->we_i = VL_RAND_RESET_I(1);
    vlSelf->adr_i = VL_RAND_RESET_I(30);
    vlSelf->dat_i = VL_RAND_RESET_I(32);
    vlSelf->ack_o = VL_RAND_RESET_I(1);
    vlSelf->dat_o = VL_RAND_RESET_I(32);
    vlSelf->w8a8_mmio__DOT__op_q = VL_RAND_RESET_I(32);
    vlSelf->w8a8_mmio__DOT__lo_q = VL_RAND_RESET_I(32);
    vlSelf->w8a8_mmio__DOT__hi_q = VL_RAND_RESET_I(32);
    vlSelf->w8a8_mmio__DOT__scale_q = VL_RAND_RESET_I(32);
    vlSelf->w8a8_mmio__DOT__status_q = VL_RAND_RESET_I(2);
    vlSelf->w8a8_mmio__DOT__scale_valid = VL_RAND_RESET_I(1);
    vlSelf->w8a8_mmio__DOT__invalid_scale = VL_RAND_RESET_I(1);
    vlSelf->w8a8_mmio__DOT__hi_misfit = VL_RAND_RESET_I(1);
    vlSelf->w8a8_mmio__DOT__req = VL_RAND_RESET_I(1);
    vlSelf->w8a8_mmio__DOT__ack_q = VL_RAND_RESET_I(1);
    vlSelf->w8a8_mmio__DOT__we_q = VL_RAND_RESET_I(1);
    vlSelf->w8a8_mmio__DOT__adr_q = VL_RAND_RESET_I(4);
    vlSelf->w8a8_mmio__DOT__dat_q = VL_RAND_RESET_I(32);
    vlSelf->w8a8_mmio__DOT__wr = VL_RAND_RESET_I(1);
    vlSelf->__Vtrigprevexpr___TOP__clk_i__0 = VL_RAND_RESET_I(1);
    vlSelf->__Vtrigprevexpr___TOP__rst_ni__0 = VL_RAND_RESET_I(1);
}
