# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "Tasks" / "001 Java programming language" / "AM" / "01_introduction_to_programming_tasks_AM.html"

# Complete corrected Armenian content for tasks section (from line 271)
body = r'''      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ի՞նչով է տարբերվում <strong>ալգորիթմը</strong> <strong>ծրագրից</strong>: Բերեք կարճ օրինակ:</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան հարց 1">
          <strong>Պատասխան:</strong> Ալգորիթմը խնդիրը լուծելու համար քայլերի տրամաբանական հաջորդականություն է (կարող է նկարագրվել բառերով, կեղծկոդով կամ բլոկ-սխեմայով): ծրագիրը ալգորիթմ է, որը գրված է ծրագրավորման լեզվով և պատրաստ է համակարգչի կողմից կատարման:<br><br>
          <strong>Օրինակ:</strong> «երկու թվից մեծը գտնել» ալգորիթմը կարելի է նկարագրել բառերով; Java ծրագիրը արդեն կոնկրետ կոդ է լեզվի շարահյուսությամբ, որը կոմպիլյացվում և գործարկվում է:
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Թվարկեք <strong>ալգորիթմի հինգ հիմնական հատկությունը</strong> և յուրաքանչյուրը մեկ նախադասությամբ բացատրեք:</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան հարց 2">
          <strong>Պատասխան:</strong>
          <ul>
            <li><strong>Դիսկրետություն</strong> — ալգորիթմը կազմված է առանձին հաջորդական քայլերից։</li>
            <li><strong>Որոշակիություն</strong> — յուրաքանչյուր քայլ միանշանակ է և չի թույլատրում տարբեր մեկնաբանություններ։</li>
            <li><strong>Վերջավորություն</strong> — ալգորիթմը ավարտվում է քայլերի վերջավոր քանակով։</li>
            <li><strong>Զանգվածայնություն</strong> — լուծում է ոչ թե մեկ կոնկրետ դեպք, այլ միատեսակ խնդիրների դասը։</li>
            <li><strong>Արդյունավետություն</strong> — միշտ հանգեցնում է ակնկալվող արդյունքին։</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Բացատրեք <strong>կոմպիլյատորի</strong> և <strong>ինտերպրետատորի</strong> միջևի տարբերությունը։ Ինչպե՞ս է Java-ն համադրում երկու մոտեցումները։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան հարց 3">
          <strong>Պատասխան:</strong> Կոմպիլյատորը նախապես ամբողջ սկզբնական կոդը թարգմանում է մեքենայական կամ միջանկյալ կոդի (օրինակ՝ ստեղծում է <code>.class</code> ֆայլ)։ Ինտերպրետատորը կոդը կատarում է տող առ տող գործarkman jnjacqum, aranc arandzin katarvox fayli։<br><br>
          <strong>Java:</strong> սկզբնական կոդը (<code>.java</code>) <code>javac</code> կոմպիլyատորով կոմպիլyացվում է բайթ-կոդի (<code>.class</code>), ապա JVM-ը կատarում է այդ բайթ-կոդը (ինտերպրետացիա և/կամ JIT-կոմպիլyացիա «թռիչքի ընթացքում»)։ Սա ապahovum e hartakan ankahuthun՝ WORA kargaxos@։
        </div>
      </div>
'''

print("Script placeholder - writing full file via Write tool instead")
