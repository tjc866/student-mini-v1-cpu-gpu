// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vw8a8_mmio.h for the primary calling header

#include "Vw8a8_mmio__pch.h"
#include "Vw8a8_mmio___024root.h"

void Vw8a8_mmio___024root___ico_sequent__TOP__0(Vw8a8_mmio___024root* vlSelf);

void Vw8a8_mmio___024root___eval_ico(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_ico\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((1ULL & vlSelfRef.__VicoTriggered.word(0U))) {
        Vw8a8_mmio___024root___ico_sequent__TOP__0(vlSelf);
    }
}

VL_INLINE_OPT void Vw8a8_mmio___024root___ico_sequent__TOP__0(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___ico_sequent__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.w8a8_mmio__DOT__req = ((IData)(vlSelfRef.cyc_i) 
                                     & ((IData)(vlSelfRef.sel_i) 
                                        & ((~ (IData)(vlSelfRef.w8a8_mmio__DOT__ack_q)) 
                                           & (IData)(vlSelfRef.stb_i))));
}

void Vw8a8_mmio___024root___eval_triggers__ico(Vw8a8_mmio___024root* vlSelf);

bool Vw8a8_mmio___024root___eval_phase__ico(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_phase__ico\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VicoExecute;
    // Body
    Vw8a8_mmio___024root___eval_triggers__ico(vlSelf);
    __VicoExecute = vlSelfRef.__VicoTriggered.any();
    if (__VicoExecute) {
        Vw8a8_mmio___024root___eval_ico(vlSelf);
    }
    return (__VicoExecute);
}

void Vw8a8_mmio___024root___eval_act(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

void Vw8a8_mmio___024root___nba_sequent__TOP__0(Vw8a8_mmio___024root* vlSelf);

void Vw8a8_mmio___024root___eval_nba(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((3ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        Vw8a8_mmio___024root___nba_sequent__TOP__0(vlSelf);
    }
}

VL_INLINE_OPT void Vw8a8_mmio___024root___nba_sequent__TOP__0(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___nba_sequent__TOP__0\n"); );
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
    if (vlSelfRef.rst_ni) {
        if (vlSelfRef.w8a8_mmio__DOT__wr) {
            if ((1U & (~ ((IData)(vlSelfRef.w8a8_mmio__DOT__adr_q) 
                          >> 3U)))) {
                if ((4U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))) {
                    if ((1U & (~ ((IData)(vlSelfRef.w8a8_mmio__DOT__adr_q) 
                                  >> 1U)))) {
                        if ((1U & (~ (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q)))) {
                            vlSelfRef.w8a8_mmio__DOT__status_q 
                                = ((1U & vlSelfRef.w8a8_mmio__DOT__op_q)
                                    ? ((IData)(vlSelfRef.w8a8_mmio__DOT__invalid_scale)
                                        ? 1U : ((IData)(vlSelfRef.w8a8_mmio__DOT__hi_misfit)
                                                 ? 2U
                                                 : 0U))
                                    : ((IData)(vlSelfRef.w8a8_mmio__DOT__scale_valid)
                                        ? 0U : 1U));
                        }
                    }
                }
                if ((1U & (~ ((IData)(vlSelfRef.w8a8_mmio__DOT__adr_q) 
                              >> 2U)))) {
                    if ((2U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))) {
                        if ((1U & (~ (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q)))) {
                            vlSelfRef.w8a8_mmio__DOT__hi_q 
                                = vlSelfRef.w8a8_mmio__DOT__dat_q;
                        }
                        if ((1U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))) {
                            vlSelfRef.w8a8_mmio__DOT__scale_q 
                                = vlSelfRef.w8a8_mmio__DOT__dat_q;
                        }
                    }
                    if ((1U & (~ ((IData)(vlSelfRef.w8a8_mmio__DOT__adr_q) 
                                  >> 1U)))) {
                        if ((1U & (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q))) {
                            vlSelfRef.w8a8_mmio__DOT__lo_q 
                                = vlSelfRef.w8a8_mmio__DOT__dat_q;
                        }
                        if ((1U & (~ (IData)(vlSelfRef.w8a8_mmio__DOT__adr_q)))) {
                            vlSelfRef.w8a8_mmio__DOT__op_q 
                                = vlSelfRef.w8a8_mmio__DOT__dat_q;
                        }
                    }
                }
            }
        }
        if (vlSelfRef.w8a8_mmio__DOT__req) {
            vlSelfRef.w8a8_mmio__DOT__we_q = vlSelfRef.we_i;
            vlSelfRef.w8a8_mmio__DOT__dat_q = vlSelfRef.dat_i;
            vlSelfRef.w8a8_mmio__DOT__adr_q = (0xfU 
                                               & vlSelfRef.adr_i);
        }
    } else {
        vlSelfRef.w8a8_mmio__DOT__we_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__hi_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__lo_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__scale_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__status_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__op_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__dat_q = 0U;
        vlSelfRef.w8a8_mmio__DOT__adr_q = 0U;
    }
    vlSelfRef.w8a8_mmio__DOT__ack_q = ((IData)(vlSelfRef.rst_ni) 
                                       && (IData)(vlSelfRef.w8a8_mmio__DOT__req));
    vlSelfRef.ack_o = vlSelfRef.w8a8_mmio__DOT__ack_q;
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
    vlSelfRef.w8a8_mmio__DOT__wr = ((IData)(vlSelfRef.w8a8_mmio__DOT__ack_q) 
                                    & (IData)(vlSelfRef.w8a8_mmio__DOT__we_q));
    vlSelfRef.w8a8_mmio__DOT__req = ((IData)(vlSelfRef.cyc_i) 
                                     & ((IData)(vlSelfRef.sel_i) 
                                        & ((~ (IData)(vlSelfRef.w8a8_mmio__DOT__ack_q)) 
                                           & (IData)(vlSelfRef.stb_i))));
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

void Vw8a8_mmio___024root___eval_triggers__act(Vw8a8_mmio___024root* vlSelf);

bool Vw8a8_mmio___024root___eval_phase__act(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_phase__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    VlTriggerVec<2> __VpreTriggered;
    CData/*0:0*/ __VactExecute;
    // Body
    Vw8a8_mmio___024root___eval_triggers__act(vlSelf);
    __VactExecute = vlSelfRef.__VactTriggered.any();
    if (__VactExecute) {
        __VpreTriggered.andNot(vlSelfRef.__VactTriggered, vlSelfRef.__VnbaTriggered);
        vlSelfRef.__VnbaTriggered.thisOr(vlSelfRef.__VactTriggered);
        Vw8a8_mmio___024root___eval_act(vlSelf);
    }
    return (__VactExecute);
}

bool Vw8a8_mmio___024root___eval_phase__nba(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_phase__nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VnbaExecute;
    // Body
    __VnbaExecute = vlSelfRef.__VnbaTriggered.any();
    if (__VnbaExecute) {
        Vw8a8_mmio___024root___eval_nba(vlSelf);
        vlSelfRef.__VnbaTriggered.clear();
    }
    return (__VnbaExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__ico(Vw8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__nba(Vw8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
#ifdef VL_DEBUG
VL_ATTR_COLD void Vw8a8_mmio___024root___dump_triggers__act(Vw8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG

void Vw8a8_mmio___024root___eval(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    IData/*31:0*/ __VicoIterCount;
    CData/*0:0*/ __VicoContinue;
    IData/*31:0*/ __VnbaIterCount;
    CData/*0:0*/ __VnbaContinue;
    // Body
    __VicoIterCount = 0U;
    vlSelfRef.__VicoFirstIteration = 1U;
    __VicoContinue = 1U;
    while (__VicoContinue) {
        if (VL_UNLIKELY((0x64U < __VicoIterCount))) {
#ifdef VL_DEBUG
            Vw8a8_mmio___024root___dump_triggers__ico(vlSelf);
#endif
            VL_FATAL_MT("/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv", 21, "", "Input combinational region did not converge.");
        }
        __VicoIterCount = ((IData)(1U) + __VicoIterCount);
        __VicoContinue = 0U;
        if (Vw8a8_mmio___024root___eval_phase__ico(vlSelf)) {
            __VicoContinue = 1U;
        }
        vlSelfRef.__VicoFirstIteration = 0U;
    }
    __VnbaIterCount = 0U;
    __VnbaContinue = 1U;
    while (__VnbaContinue) {
        if (VL_UNLIKELY((0x64U < __VnbaIterCount))) {
#ifdef VL_DEBUG
            Vw8a8_mmio___024root___dump_triggers__nba(vlSelf);
#endif
            VL_FATAL_MT("/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv", 21, "", "NBA region did not converge.");
        }
        __VnbaIterCount = ((IData)(1U) + __VnbaIterCount);
        __VnbaContinue = 0U;
        vlSelfRef.__VactIterCount = 0U;
        vlSelfRef.__VactContinue = 1U;
        while (vlSelfRef.__VactContinue) {
            if (VL_UNLIKELY((0x64U < vlSelfRef.__VactIterCount))) {
#ifdef VL_DEBUG
                Vw8a8_mmio___024root___dump_triggers__act(vlSelf);
#endif
                VL_FATAL_MT("/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv", 21, "", "Active region did not converge.");
            }
            vlSelfRef.__VactIterCount = ((IData)(1U) 
                                         + vlSelfRef.__VactIterCount);
            vlSelfRef.__VactContinue = 0U;
            if (Vw8a8_mmio___024root___eval_phase__act(vlSelf)) {
                vlSelfRef.__VactContinue = 1U;
            }
        }
        if (Vw8a8_mmio___024root___eval_phase__nba(vlSelf)) {
            __VnbaContinue = 1U;
        }
    }
}

#ifdef VL_DEBUG
void Vw8a8_mmio___024root___eval_debug_assertions(Vw8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vw8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vw8a8_mmio___024root___eval_debug_assertions\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if (VL_UNLIKELY((vlSelfRef.clk_i & 0xfeU))) {
        Verilated::overWidthError("clk_i");}
    if (VL_UNLIKELY((vlSelfRef.rst_ni & 0xfeU))) {
        Verilated::overWidthError("rst_ni");}
    if (VL_UNLIKELY((vlSelfRef.sel_i & 0xfeU))) {
        Verilated::overWidthError("sel_i");}
    if (VL_UNLIKELY((vlSelfRef.cyc_i & 0xfeU))) {
        Verilated::overWidthError("cyc_i");}
    if (VL_UNLIKELY((vlSelfRef.stb_i & 0xfeU))) {
        Verilated::overWidthError("stb_i");}
    if (VL_UNLIKELY((vlSelfRef.we_i & 0xfeU))) {
        Verilated::overWidthError("we_i");}
    if (VL_UNLIKELY((vlSelfRef.adr_i & 0xc0000000U))) {
        Verilated::overWidthError("adr_i");}
}
#endif  // VL_DEBUG
