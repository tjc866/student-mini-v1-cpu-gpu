// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8_mmio.h for the primary calling header

#include "Vtb_w8a8_mmio__pch.h"
#include "Vtb_w8a8_mmio___024root.h"

VlCoroutine Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__0(Vtb_w8a8_mmio___024root* vlSelf);
VlCoroutine Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__1(Vtb_w8a8_mmio___024root* vlSelf);

void Vtb_w8a8_mmio___024root___eval_initial(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_initial\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__0(vlSelf);
    Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__1(vlSelf);
    vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__clk__0 
        = vlSelfRef.tb_w8a8_mmio__DOT__clk;
    vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__rst_n__0 
        = vlSelfRef.tb_w8a8_mmio__DOT__rst_n;
}

VL_INLINE_OPT VlCoroutine Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__1(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__1\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    while (1U) {
        co_await vlSelfRef.__VdlySched.delay(0x1388ULL, 
                                             nullptr, 
                                             "rtl/tb_w8a8_mmio.sv", 
                                             21);
        vlSelfRef.tb_w8a8_mmio__DOT__clk = (1U & (~ (IData)(vlSelfRef.tb_w8a8_mmio__DOT__clk)));
    }
}

void Vtb_w8a8_mmio___024root___act_comb__TOP__0(Vtb_w8a8_mmio___024root* vlSelf);

void Vtb_w8a8_mmio___024root___eval_act(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((0xdULL & vlSelfRef.__VactTriggered.word(0U))) {
        Vtb_w8a8_mmio___024root___act_comb__TOP__0(vlSelf);
    }
}

VL_INLINE_OPT void Vtb_w8a8_mmio___024root___act_comb__TOP__0(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___act_comb__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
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
}

void Vtb_w8a8_mmio___024root___nba_sequent__TOP__0(Vtb_w8a8_mmio___024root* vlSelf);
void Vtb_w8a8_mmio___024root___nba_comb__TOP__0(Vtb_w8a8_mmio___024root* vlSelf);
void Vtb_w8a8_mmio___024root___nba_comb__TOP__1(Vtb_w8a8_mmio___024root* vlSelf);

void Vtb_w8a8_mmio___024root___eval_nba(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((3ULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        Vtb_w8a8_mmio___024root___nba_sequent__TOP__0(vlSelf);
    }
    if ((0xdULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        Vtb_w8a8_mmio___024root___nba_comb__TOP__0(vlSelf);
    }
    if ((0xfULL & vlSelfRef.__VnbaTriggered.word(0U))) {
        Vtb_w8a8_mmio___024root___nba_comb__TOP__1(vlSelf);
    }
}

VL_INLINE_OPT void Vtb_w8a8_mmio___024root___nba_sequent__TOP__0(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___nba_sequent__TOP__0\n"); );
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
    VlWide<3>/*95:0*/ __Vtemp_6;
    VlWide<3>/*95:0*/ __Vtemp_8;
    VlWide<3>/*95:0*/ __Vtemp_9;
    VlWide<3>/*95:0*/ __Vtemp_10;
    VlWide<3>/*95:0*/ __Vtemp_11;
    VlWide<3>/*95:0*/ __Vtemp_15;
    VlWide<3>/*95:0*/ __Vtemp_17;
    VlWide<3>/*95:0*/ __Vtemp_20;
    VlWide<3>/*95:0*/ __Vtemp_21;
    VlWide<3>/*95:0*/ __Vtemp_23;
    VlWide<3>/*95:0*/ __Vtemp_25;
    VlWide<3>/*95:0*/ __Vtemp_26;
    VlWide<3>/*95:0*/ __Vtemp_27;
    VlWide<3>/*95:0*/ __Vtemp_28;
    // Body
    if (vlSelfRef.tb_w8a8_mmio__DOT__rst_n) {
        if (vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__wr) {
            if ((1U & (~ (vlSelfRef.tb_w8a8_mmio__DOT__adr 
                          >> 3U)))) {
                if ((4U & vlSelfRef.tb_w8a8_mmio__DOT__adr)) {
                    if ((1U & (~ (vlSelfRef.tb_w8a8_mmio__DOT__adr 
                                  >> 1U)))) {
                        if ((1U & (~ vlSelfRef.tb_w8a8_mmio__DOT__adr))) {
                            if ((1U & vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__op_q)) {
                                vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__result_q 
                                    = (((- (IData)(
                                                   (1U 
                                                    & ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__i8) 
                                                       >> 7U)))) 
                                        << 8U) | (IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__i8));
                                vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__status_q 
                                    = ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__invalid_scale)
                                        ? 1U : (((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q 
                                                  >> 0x10U) 
                                                 != 
                                                 (0xffffU 
                                                  & (- (IData)(
                                                               (1U 
                                                                & (vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q 
                                                                   >> 0xfU))))))
                                                 ? 2U
                                                 : 0U));
                            } else {
                                vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__result_q 
                                    = (((- (IData)(
                                                   (1U 
                                                    & ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__q5_11) 
                                                       >> 0xfU)))) 
                                        << 0x10U) | (IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__q5_11));
                                vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__status_q 
                                    = ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_valid)
                                        ? 0U : 1U);
                            }
                        }
                    }
                }
                if ((1U & (~ (vlSelfRef.tb_w8a8_mmio__DOT__adr 
                              >> 2U)))) {
                    if ((1U & (~ (vlSelfRef.tb_w8a8_mmio__DOT__adr 
                                  >> 1U)))) {
                        if ((1U & vlSelfRef.tb_w8a8_mmio__DOT__adr)) {
                            vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q 
                                = vlSelfRef.tb_w8a8_mmio__DOT__wdat;
                        }
                        if ((1U & (~ vlSelfRef.tb_w8a8_mmio__DOT__adr))) {
                            vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__op_q 
                                = vlSelfRef.tb_w8a8_mmio__DOT__wdat;
                        }
                    }
                    if ((2U & vlSelfRef.tb_w8a8_mmio__DOT__adr)) {
                        if ((1U & vlSelfRef.tb_w8a8_mmio__DOT__adr)) {
                            vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                                = vlSelfRef.tb_w8a8_mmio__DOT__wdat;
                        }
                        if ((1U & (~ vlSelfRef.tb_w8a8_mmio__DOT__adr))) {
                            vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q 
                                = vlSelfRef.tb_w8a8_mmio__DOT__wdat;
                        }
                    }
                }
            }
        }
    } else {
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__result_q = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__status_q = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__op_q = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q = 0U;
    }
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_valid 
        = ((~ ((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                >> 0x1fU) | (0xffU == (0xffU & (vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q 
                                                >> 0x17U))))) 
           & ((0x37800000U <= vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q) 
              & (0x47800000U >= vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_q)));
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
        VL_SHIFTL_WWI(96,96,32, __Vtemp_2, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__right_shift);
        VL_SUB_W(3, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__remainder, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__extended, __Vtemp_2);
        __Vtemp_3[0U] = 1U;
        __Vtemp_3[1U] = 0U;
        __Vtemp_3[2U] = 0U;
        VL_SHIFTL_WWI(96,96,32, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__half, __Vtemp_3, 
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
            __Vtemp_4[0U] = 1U;
            __Vtemp_4[1U] = 0U;
            __Vtemp_4[2U] = 0U;
            VL_ADD_W(3, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude, __Vtemp_4, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__quotient);
        }
    }
    __Vtemp_5[0U] = 0x8000U;
    __Vtemp_5[1U] = 0U;
    __Vtemp_5[2U] = 0U;
    __Vtemp_6[0U] = 0x7fffU;
    __Vtemp_6[1U] = 0U;
    __Vtemp_6[2U] = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__q5_11 = 
        ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__scale_valid)
          ? (0xffffU & ((vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q 
                         >> 0x1fU) ? (VL_LTE_W(3, __Vtemp_5, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude)
                                       ? 0x8000U : 
                                      (- tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U]))
                         : (VL_LTE_W(3, __Vtemp_6, tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude)
                             ? 0x7fffU : tb_w8a8_mmio__DOT__dut__DOT__u_q511__DOT__rounded_magnitude[0U])))
          : 0U);
    tb_w8a8_mmio__DOT__dut__DOT__value48 = (((QData)((IData)(
                                                             (0xffffU 
                                                              & vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__hi_q))) 
                                             << 0x20U) 
                                            | (QData)((IData)(vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__lo_q)));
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
        __Vtemp_8[0U] = (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude);
        __Vtemp_8[1U] = (IData)((tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude 
                                 >> 0x20U));
        __Vtemp_8[2U] = 0U;
        VL_SHIFTL_WWI(81,81,32, __Vtemp_9, __Vtemp_8, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift);
        __Vtemp_10[0U] = (IData)(tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude);
        __Vtemp_10[1U] = (IData)((tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__magnitude 
                                  >> 0x20U));
        __Vtemp_10[2U] = 0U;
        VL_SHIFTR_WWI(81,81,32, __Vtemp_11, __Vtemp_10, 
                      (- tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift));
        if (VL_LTES_III(32, 0U, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__shift)) {
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[0U] 
                = __Vtemp_9[0U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[1U] 
                = __Vtemp_9[1U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[2U] 
                = (0x1ffffU & __Vtemp_9[2U]);
        } else {
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[0U] 
                = __Vtemp_11[0U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[1U] 
                = __Vtemp_11[1U];
            tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator[2U] 
                = (0x1ffffU & __Vtemp_11[2U]);
        }
        VL_DIV_WWW(81, __Vtemp_15, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide);
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[0U] 
            = __Vtemp_15[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[1U] 
            = __Vtemp_15[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[2U] 
            = (0x1ffffU & __Vtemp_15[2U]);
        VL_MODDIV_WWW(81, __Vtemp_17, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__numerator, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide);
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[0U] 
            = __Vtemp_17[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[1U] 
            = __Vtemp_17[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder[2U] 
            = (0x1ffffU & __Vtemp_17[2U]);
        VL_SHIFTL_WWI(81,81,32, __Vtemp_20, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder, 1U);
        __Vtemp_21[0U] = __Vtemp_20[0U];
        __Vtemp_21[1U] = __Vtemp_20[1U];
        __Vtemp_21[2U] = (0x1ffffU & __Vtemp_20[2U]);
        VL_SHIFTL_WWI(81,81,32, __Vtemp_23, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__remainder, 1U);
        __Vtemp_25[0U] = (VL_GT_W(3, __Vtemp_21, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide) 
                          | ((0U == (((__Vtemp_23[0U] 
                                       ^ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[0U]) 
                                      | (__Vtemp_23[1U] 
                                         ^ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[1U])) 
                                     | ((0x1ffffU & 
                                         __Vtemp_23[2U]) 
                                        ^ tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__significand_wide[2U]))) 
                             & tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient[0U]));
        __Vtemp_25[1U] = 0U;
        __Vtemp_25[2U] = 0U;
        VL_ADD_W(3, __Vtemp_26, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__quotient, __Vtemp_25);
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U] 
            = __Vtemp_26[0U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[1U] 
            = __Vtemp_26[1U];
        tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[2U] 
            = (0x1ffffU & __Vtemp_26[2U]);
        __Vtemp_27[0U] = 0x80U;
        __Vtemp_27[1U] = 0U;
        __Vtemp_27[2U] = 0U;
        __Vtemp_28[0U] = 0x7fU;
        __Vtemp_28[1U] = 0U;
        __Vtemp_28[2U] = 0U;
        vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__i8 = 
            (0xffU & ((1U & (IData)((tb_w8a8_mmio__DOT__dut__DOT__value48 
                                     >> 0x2fU))) ? 
                      (VL_LTE_W(3, __Vtemp_27, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded)
                        ? 0x80U : (- tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U]))
                       : (VL_LT_W(3, __Vtemp_28, tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded)
                           ? 0x7fU : tb_w8a8_mmio__DOT__dut__DOT__u_rq__DOT__rounded[0U])));
    }
}

VL_INLINE_OPT void Vtb_w8a8_mmio___024root___nba_comb__TOP__0(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___nba_comb__TOP__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.tb_w8a8_mmio__DOT__dut__DOT__wr = (((IData)(vlSelfRef.tb_w8a8_mmio__DOT__sel) 
                                                  & ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__cyc) 
                                                     & (IData)(vlSelfRef.tb_w8a8_mmio__DOT__stb))) 
                                                 & (IData)(vlSelfRef.tb_w8a8_mmio__DOT__we));
}

VL_INLINE_OPT void Vtb_w8a8_mmio___024root___nba_comb__TOP__1(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___nba_comb__TOP__1\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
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
}

void Vtb_w8a8_mmio___024root___timing_resume(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___timing_resume\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((4ULL & vlSelfRef.__VactTriggered.word(0U))) {
        vlSelfRef.__VtrigSched_h4e0dcd15__0.resume(
                                                   "@(negedge tb_w8a8_mmio.clk)");
    }
    if ((1ULL & vlSelfRef.__VactTriggered.word(0U))) {
        vlSelfRef.__VtrigSched_h4e0dcd54__0.resume(
                                                   "@(posedge tb_w8a8_mmio.clk)");
    }
    if ((8ULL & vlSelfRef.__VactTriggered.word(0U))) {
        vlSelfRef.__VdlySched.resume();
    }
}

void Vtb_w8a8_mmio___024root___timing_commit(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___timing_commit\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if ((! (4ULL & vlSelfRef.__VactTriggered.word(0U)))) {
        vlSelfRef.__VtrigSched_h4e0dcd15__0.commit(
                                                   "@(negedge tb_w8a8_mmio.clk)");
    }
    if ((! (1ULL & vlSelfRef.__VactTriggered.word(0U)))) {
        vlSelfRef.__VtrigSched_h4e0dcd54__0.commit(
                                                   "@(posedge tb_w8a8_mmio.clk)");
    }
}

void Vtb_w8a8_mmio___024root___eval_triggers__act(Vtb_w8a8_mmio___024root* vlSelf);

bool Vtb_w8a8_mmio___024root___eval_phase__act(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_phase__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    VlTriggerVec<4> __VpreTriggered;
    CData/*0:0*/ __VactExecute;
    // Body
    Vtb_w8a8_mmio___024root___eval_triggers__act(vlSelf);
    Vtb_w8a8_mmio___024root___timing_commit(vlSelf);
    __VactExecute = vlSelfRef.__VactTriggered.any();
    if (__VactExecute) {
        __VpreTriggered.andNot(vlSelfRef.__VactTriggered, vlSelfRef.__VnbaTriggered);
        vlSelfRef.__VnbaTriggered.thisOr(vlSelfRef.__VactTriggered);
        Vtb_w8a8_mmio___024root___timing_resume(vlSelf);
        Vtb_w8a8_mmio___024root___eval_act(vlSelf);
    }
    return (__VactExecute);
}

bool Vtb_w8a8_mmio___024root___eval_phase__nba(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_phase__nba\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    CData/*0:0*/ __VnbaExecute;
    // Body
    __VnbaExecute = vlSelfRef.__VnbaTriggered.any();
    if (__VnbaExecute) {
        Vtb_w8a8_mmio___024root___eval_nba(vlSelf);
        vlSelfRef.__VnbaTriggered.clear();
    }
    return (__VnbaExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__nba(Vtb_w8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG
#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__act(Vtb_w8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG

void Vtb_w8a8_mmio___024root___eval(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval\n"); );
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
            Vtb_w8a8_mmio___024root___dump_triggers__nba(vlSelf);
#endif
            VL_FATAL_MT("rtl/tb_w8a8_mmio.sv", 8, "", "NBA region did not converge.");
        }
        __VnbaIterCount = ((IData)(1U) + __VnbaIterCount);
        __VnbaContinue = 0U;
        vlSelfRef.__VactIterCount = 0U;
        vlSelfRef.__VactContinue = 1U;
        while (vlSelfRef.__VactContinue) {
            if (VL_UNLIKELY((0x64U < vlSelfRef.__VactIterCount))) {
#ifdef VL_DEBUG
                Vtb_w8a8_mmio___024root___dump_triggers__act(vlSelf);
#endif
                VL_FATAL_MT("rtl/tb_w8a8_mmio.sv", 8, "", "Active region did not converge.");
            }
            vlSelfRef.__VactIterCount = ((IData)(1U) 
                                         + vlSelfRef.__VactIterCount);
            vlSelfRef.__VactContinue = 0U;
            if (Vtb_w8a8_mmio___024root___eval_phase__act(vlSelf)) {
                vlSelfRef.__VactContinue = 1U;
            }
        }
        if (Vtb_w8a8_mmio___024root___eval_phase__nba(vlSelf)) {
            __VnbaContinue = 1U;
        }
    }
}

#ifdef VL_DEBUG
void Vtb_w8a8_mmio___024root___eval_debug_assertions(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_debug_assertions\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
}
#endif  // VL_DEBUG
