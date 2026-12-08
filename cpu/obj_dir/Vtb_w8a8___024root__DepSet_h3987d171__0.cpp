// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8.h for the primary calling header

#include "Vtb_w8a8__pch.h"
#include "Vtb_w8a8__Syms.h"
#include "Vtb_w8a8___024root.h"

VL_INLINE_OPT VlCoroutine Vtb_w8a8___024root___eval_initial__TOP__Vtiming__0(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_initial__TOP__Vtiming__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    IData/*31:0*/ tb_w8a8__DOT__unnamedblk1__DOT__i;
    tb_w8a8__DOT__unnamedblk1__DOT__i = 0;
    VlWide<5>/*159:0*/ __Vtemp_1;
    // Body
    __Vtemp_1[0U] = 0x2e686578U;
    __Vtemp_1[1U] = 0x5f766563U;
    __Vtemp_1[2U] = 0x732f7462U;
    __Vtemp_1[3U] = 0x63746f72U;
    __Vtemp_1[4U] = 0x7665U;
    VL_READMEM_N(true, 128, 4741, 0, VL_CVT_PACK_STR_NW(5, __Vtemp_1)
                 ,  &(vlSelfRef.tb_w8a8__DOT__vec), 0
                 , ~0ULL);
    tb_w8a8__DOT__unnamedblk1__DOT__i = 0U;
    while (VL_GTS_III(32, 0x1285U, tb_w8a8__DOT__unnamedblk1__DOT__i)) {
        vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value 
            = (((QData)((IData)(((0x1284U >= (0x1fffU 
                                              & tb_w8a8__DOT__unnamedblk1__DOT__i))
                                  ? vlSelfRef.tb_w8a8__DOT__vec
                                 [(0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i)][3U]
                                  : 0U))) << 0x20U) 
               | (QData)((IData)(((0x1284U >= (0x1fffU 
                                               & tb_w8a8__DOT__unnamedblk1__DOT__i))
                                   ? vlSelfRef.tb_w8a8__DOT__vec
                                  [(0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i)][2U]
                                   : 0U))));
        if ((0x1284U >= (0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i))) {
            vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale 
                = vlSelfRef.tb_w8a8__DOT__vec[(0x1fffU 
                                               & tb_w8a8__DOT__unnamedblk1__DOT__i)][1U];
            vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want 
                = (0xffffffU & vlSelfRef.tb_w8a8__DOT__vec
                   [(0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i)][0U]);
        } else {
            vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale = 0U;
            vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want = 0U;
        }
        vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op 
            = (((0x1284U >= (0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i))
                 ? vlSelfRef.tb_w8a8__DOT__vec[(0x1fffU 
                                                & tb_w8a8__DOT__unnamedblk1__DOT__i)][0U]
                 : 0U) >> 0x1cU);
        vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st 
            = (0xfU & (((0x1284U >= (0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i))
                         ? vlSelfRef.tb_w8a8__DOT__vec
                        [(0x1fffU & tb_w8a8__DOT__unnamedblk1__DOT__i)][0U]
                         : 0U) >> 0x18U));
        vlSelfRef.tb_w8a8__DOT__q511_value = (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value);
        vlSelfRef.tb_w8a8__DOT__rq_value = (0xffffffffffffULL 
                                            & vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value);
        vlSelfRef.tb_w8a8__DOT__scale_bits = vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale;
        co_await vlSelfRef.__VdlySched.delay(0x3e8ULL, 
                                             nullptr, 
                                             "rtl/tb_w8a8.sv", 
                                             65);
        vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 0U;
        if ((0U == (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op))) {
            if ((0U == (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st))) {
                vlSelfRef.tb_w8a8__DOT__checked = ((IData)(1U) 
                                                   + vlSelfRef.tb_w8a8__DOT__checked);
                if ((1U & ((~ (IData)(vlSelfRef.tb_w8a8__DOT__scale_valid)) 
                           | ((IData)(vlSelfRef.tb_w8a8__DOT__q5_11) 
                              != (0xffffU & vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want))))) {
                    vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                }
            } else if ((0xeU == (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st))) {
                vlSelfRef.tb_w8a8__DOT__checked = ((IData)(1U) 
                                                   + vlSelfRef.tb_w8a8__DOT__checked);
                if (vlSelfRef.tb_w8a8__DOT__scale_valid) {
                    vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                }
            }
        } else if ((1U == (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op))) {
            if ((0U == (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st))) {
                vlSelfRef.tb_w8a8__DOT__checked = ((IData)(1U) 
                                                   + vlSelfRef.tb_w8a8__DOT__checked);
                if (((IData)(vlSelfRef.tb_w8a8__DOT__invalid_scale) 
                     | ((IData)(vlSelfRef.tb_w8a8__DOT__i8) 
                        != (0xffU & vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want)))) {
                    vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                }
            } else if ((0xeU == (IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st))) {
                vlSelfRef.tb_w8a8__DOT__checked = ((IData)(1U) 
                                                   + vlSelfRef.tb_w8a8__DOT__checked);
                if ((1U & (~ (IData)(vlSelfRef.tb_w8a8__DOT__invalid_scale)))) {
                    vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                }
            }
        } else {
            vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
        }
        if (vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad) {
            vlSelfRef.tb_w8a8__DOT__mismatches = ((IData)(1U) 
                                                  + vlSelfRef.tb_w8a8__DOT__mismatches);
            if (VL_UNLIKELY((0x14U >= vlSelfRef.tb_w8a8__DOT__mismatches))) {
                VL_WRITEF_NX("MISMATCH #%0d op=%0# value=0x%016x scale=0x%08x st=%0d rtl(q5_11=%0d valid=%0b i8=%0d inv=%0b) want=0x%06x\n",0,
                             32,tb_w8a8__DOT__unnamedblk1__DOT__i,
                             4,(IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op),
                             64,vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value,
                             32,vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale,
                             4,(IData)(vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st),
                             16,vlSelfRef.tb_w8a8__DOT__q5_11,
                             1,(IData)(vlSelfRef.tb_w8a8__DOT__scale_valid),
                             8,vlSelfRef.tb_w8a8__DOT__i8,
                             1,(IData)(vlSelfRef.tb_w8a8__DOT__invalid_scale),
                             24,vlSelfRef.tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want);
            }
        }
        tb_w8a8__DOT__unnamedblk1__DOT__i = ((IData)(1U) 
                                             + tb_w8a8__DOT__unnamedblk1__DOT__i);
    }
    VL_WRITEF_NX("4741 rows, %0# checked, %0# mismatches\n",0,
                 32,vlSelfRef.tb_w8a8__DOT__checked,
                 32,vlSelfRef.tb_w8a8__DOT__mismatches);
    if (VL_UNLIKELY((0U != vlSelfRef.tb_w8a8__DOT__mismatches))) {
        VL_WRITEF_NX("[%0t] %%Fatal: tb_w8a8.sv:98: Assertion failed in %Ntb_w8a8: FAIL\n",0,
                     64,VL_TIME_UNITED_Q(1000),-9,vlSymsp->name());
        VL_STOP_MT("rtl/tb_w8a8.sv", 98, "", false);
    }
    VL_WRITEF_NX("PASS - RTL matches the golden vectors\n",0);
    VL_FINISH_MT("rtl/tb_w8a8.sv", 100, "");
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8___024root___dump_triggers__act(Vtb_w8a8___024root* vlSelf);
#endif  // VL_DEBUG

void Vtb_w8a8___024root___eval_triggers__act(Vtb_w8a8___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8___024root___eval_triggers__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VactTriggered.set(0U, vlSelfRef.__VdlySched.awaitingCurrentTime());
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtb_w8a8___024root___dump_triggers__act(vlSelf);
    }
#endif
}
