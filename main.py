from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8264350313:AAFa3sGCYt5T0xgR-r7V5-rH6uGaEwatCFY"
  # حط توكنك هنا

# دالة start - تعرض الأقسام الرئيسية
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("كيف تهدف؟ ",callback_data='sports')],
        [InlineKeyboardButton("كيف تلعب التيكي تاكا؟ ", callback_data='medical')],
        
        
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("أهلاً بك! اختر القسم الرئيسي:", reply_markup=reply_markup)

# دالة التعامل مع الضغط على الأزرار
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # الأقسام الرئيسية → تعرض الأقسام الفرعية
    if data == 'sports':
        keyboard = [
            [InlineKeyboardButton("تسديد الكرة", 
             callback_data='sports_bounce')],
            
            
            [InlineKeyboardButton("احترف المراوغة", 
             callback_data='sports_shoot')],
            [InlineKeyboardButton("رجوع", callback_data='start')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("قسم التسديد و المراوغة: اختر ما يحلو لك ايها الفاسق🦅" , reply_markup=reply_markup)

    elif data == 'medical':
        keyboard = [
            [InlineKeyboardButton("تدريب الباص ذو اللمسة الواحدة🔥", callback_data='medical_anesthesia')],
            
            
            
            [InlineKeyboardButton("تحليل وتدريب التيكي تاكا🚀", callback_data='medical_analysis')],
            
            
            
            
            [InlineKeyboardButton("رجوع", callback_data='start')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("لمسة واحدة مع اللعب الجماعي🤝⚽", reply_markup=reply_markup)

    

    # الأقسام الفرعية → تعرض نص أو رسالة محددة
    elif data == 'sports_bounce':
        keyboard = [
            [InlineKeyboardButton("فيديو 1",     url='https://youtu.be/Xp_5sW5KF3I?si=LSor3Q7P_6DFRSoy')],
            [InlineKeyboardButton("فيديو 2",     url='https://youtu.be/RzXkdYwK5mY?si=y2DeRBHdbK_B7leT')],
            
            [InlineKeyboardButton("فيديو 3",     url='https://youtu.be/MJiHXnRMy8M?si=q0N4gc7CgOgiy5WY')], 
            
            [InlineKeyboardButton("فيديو 4",     url='https://youtu.be/1TQq1g3-kto?si=r0rSedQGIVC2SG6_')], 
            
            [InlineKeyboardButton("فيديو 5",     url='https://youtu.be/svCxEtypruM?si=qqX7DlG9y5-OdhSU')], 
            
            [InlineKeyboardButton("فيديو 6",     url='https://youtu.be/tbaA_PgVbc0?si=DwOaCalKlv1sEKuv')], 
            
            [InlineKeyboardButton("فيديو 7",     url='https://youtu.be/KzuImAMslTw?si=WD0YGEAbeKigGGiU')], 
            
            [InlineKeyboardButton("فيديو 8",     url='https://youtu.be/Ebf7rPWkNpQ?si=h3997Ptdhs6k3EfV')], 
            
            [InlineKeyboardButton("فيديو 9",     url='https://youtu.be/p0OEYw73ZMM?si=qkK41i7TQZ2WuLMH')], 
            
            [InlineKeyboardButton("فيديو 10",     url='https://youtu.be/OWzIdCavt8s?si=45jjkdTEVJYjLMCE')], 
            
            
            [InlineKeyboardButton("رجوع",     callback_data='sports')]
        ]
        reply_markup =         InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(" قسم تسديد الكرة: اختر فيديو🦅", reply_markup=reply_markup)

    elif data == 'sports_shoot':
        
        keyboard = [
            [InlineKeyboardButton("فيديو 1",     url='https://youtu.be/YjoV7UH_0ZM?si=ydM85aVo_EuHgHow')],
            [InlineKeyboardButton("فيديو 2",     url='https://youtu.be/U8WCRz0Yh4Q?si=lqAZliKWmKHu-WEK')],
            
            [InlineKeyboardButton("فيديو 3",     url='https://youtu.be/L8taGwfp2sU?si=_VIjGcQDFcHXlubb')], 
            
            [InlineKeyboardButton("فيديو 4",     url='https://youtu.be/JKipMJfaf6E?si=tcqECcU0eaksSzir')], 
            
            [InlineKeyboardButton("فيديو 5",     url='https://youtu.be/mXjW78AgGu4?si=jBdGMgnoUH9BAVg3')], 
            
            [InlineKeyboardButton("فيديو 6",     url='https://youtu.be/tfv9ibAL_bk?si=UK5KH-bWNSoWTnpp')], 
            
            [InlineKeyboardButton("فيديو 7",     url='https://youtu.be/uv1kDLcWRgk?si=LLsbuqzVJjwjYp1g')], 
            
            [InlineKeyboardButton("فيديو 8",     url='https://youtu.be/o-ENxJD-SdA?si=Uvq0DNXgw89mNRZZ')], 
            
            [InlineKeyboardButton("فيديو 9",     url='https://youtu.be/ADi1A1dX9wA?si=UWW0F1Xy8j0IV8n6')], 
            
            [InlineKeyboardButton("فيديو 10",     url='https://youtu.be/Jw3JV9bdrnE?si=qz4kSs_7mymfbTew')], 
            
            
            [InlineKeyboardButton("رجوع",     callback_data='sports')]
        ]
        reply_markup =         InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("قسم احترف المراوغة: العديد من الافكار في جيبك.. فقط شاهد وتعلم🤙", reply_markup=reply_markup)

    elif data == 'medical_anesthesia':
        
        keyboard = [
            [InlineKeyboardButton("فيديو 1",     url='https://youtu.be/FCDMs3zl8GI?si=6wqbC4IgcEKSmkpx')],
            [InlineKeyboardButton("فيديو 2",     url='https://youtube.com/shorts/-SIlhJErojo?si=e1XtZt2Vw8AyrX-K')],
            
            [InlineKeyboardButton("فيديو 3",     url='https://youtube.com/shorts/jogK_WY_2JQ?si=-XzoQa4iNKYHSoMZ')], 
            
            [InlineKeyboardButton("فيديو 4",     url='https://youtube.com/shorts/x-Nb2eIVqgc?si=kkATRDJqgcShzGHv')], 
            
            [InlineKeyboardButton("فيديو 5",     url='https://youtube.com/shorts/BzBW3BA34zA?si=TXR0wsyfi1IpgAZ7')], 
            
            [InlineKeyboardButton("فيديو 6",     url='https://youtube.com/shorts/JU7A6WQClCs?si=-7b6k5SakClbW9Sq')], 
            
            [InlineKeyboardButton("فيديو 7",     url='https://youtu.be/JbOwpq_8CeM?si=ukA1mntsVCsIuYMF')], 
            
            [InlineKeyboardButton("فيديو 8",     url='https://youtube.com/shorts/9U1tR6_0qgc?si=ekpq8-6Z6xy4Gxmp')], 
            
            [InlineKeyboardButton("فيديو 9",     url='https://youtube.com/shorts/H2mZYWL41Og?si=mKRV602eL3YMZagY')], 
            
            [InlineKeyboardButton("فيديو 10",     url='https://youtu.be/P5ja67z1XIs?si=wS5O7mZKrmbBjjjn')], 
            
            
            [InlineKeyboardButton("رجوع",     callback_data='medical')]
        ]
        reply_markup =         InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text("لو صدك طبقناها باللعبة سواء بيناتنه او ضد فريق...صدكوني اللعبة تصير نار📿🤙🔥", reply_markup=reply_markup)

    elif data == 'medical_analysis':
        
        keyboard = [
            [InlineKeyboardButton("فيديو 1",     url='https://youtu.be/vhvKoRcdpUw?si=M56aBZrgbA7Mdh_k')],
            [InlineKeyboardButton("فيديو 2",     url='https://youtube.com/shorts/q5dmdOxo-kw?si=-UVW2VXI0PQkio4n')],
            
            [InlineKeyboardButton("فيديو 3",     url='https://youtu.be/E9e_pUDs4cI?si=Myy6U1dV-T02pZpu')], 
            
            [InlineKeyboardButton("فيديو 4",     url='https://youtu.be/mPIrawo7S7w?si=T2BlrxI8qKInHLto')], 
            
            [InlineKeyboardButton("فيديو 5",     url='https://youtu.be/l_0z5W2XnJI?si=D89FL6VA-E1qN5lr')], 
            
            [InlineKeyboardButton("فيديو 6",     url='https://youtu.be/nK3gOA7yXlE?si=DEGtuNhmolAJIVo2')], 
            
            [InlineKeyboardButton("فيديو 7",     url='https://youtu.be/TgoNLz2bXVs?si=dUi-b_Fq-tNa-rJs')], 
            
            [InlineKeyboardButton("فيديو 8",     url='https://youtu.be/YsWxzw7-uv4?si=T3xHZCqq0-a7wG66')], 
            
            [InlineKeyboardButton("فيديو 9",     url='https://youtu.be/-GSc4Z02DW0?si=MOHxsDZfz4ExPSoy')], 
            
            [InlineKeyboardButton("فيديو 10",     url='https://youtube.com/shorts/9-x2wGqbFkg?si=1CPSLKAO84snvycY')], 
            
            
            [InlineKeyboardButton("رجوع",     callback_data='sports')]
        ]
        reply_markup =         InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text("كل واحد من اعضاء الفريق يعوف فكرة الاهانة ويحول على فكرة اللعب الجماعي والتيكي تاكا ف مية بالمية الفوز لفريقه حته لو جان الخصم مهاريين🧙‍♂️",reply_markup=reply_markup)

    

    # زر الرجوع إلى /start
    elif data == 'start':
        keyboard = [
        [InlineKeyboardButton("كيف تهدف؟" , callback_data='sports')],
        [InlineKeyboardButton("كيف تلعب التيكي تاكا؟ ", callback_data='medical')],
        
    ]
        reply_markup =     InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            "أهلاً بك! اختر القسم الرئيسي:",
         reply_markup=reply_markup
    )

# إنشاء البوت وربطه بالدوال
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("بوت الأقسام المتفرعة شغال...")
app.run_polling()

