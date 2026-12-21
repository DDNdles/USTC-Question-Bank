"""Source variants, restored figure prompts and checked numerical solutions."""
import hashlib
import json
import math
import unittest
from pathlib import Path

from PIL import Image

COURSE = Path(__file__).resolve().parents[1] / 'courses' / '010214'
ROWS = {q['id'][7:]: q for q in map(json.loads, (COURSE / 'questions.jsonl').read_text(encoding='utf-8').splitlines())}


class TestComputerControlOriginals(unittest.TestCase):
    def test_restored_figures_and_compatibility_ids(self):
        q1 = ROWS['exam-2001-f-restored-q01']
        self.assertEqual(q1['answer']['md'], '图(b)和图(c)。')
        self.assertTrue(q1['source']['url'].endswith('#page=1'))
        for n in range(9):
            self.assertAlmostEqual(-math.sin(7 * math.pi * n / 4), math.sin(9 * math.pi * n / 4))
        self.assertLess(math.sin(5 * math.pi / 4), 0)
        q4 = ROWS['exam-2002-f-restored-q04']
        self.assertIn('P(D_1+D_2)/(1+PD_1)', q4['answer']['md'])
        self.assertTrue(q4['source']['url'].endswith('#page=11'))
        for q, part in [(q1, 'stem'), (q4, 'stem'), (ROWS['exam-2001-f-04'], 'solution'),
                        (ROWS['exam-2001-f-07'], 'solution'), (ROWS['exam-2002-f-09'], 'solution')]:
            fig, = q[part]['figures']
            path = COURSE / fig['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), fig['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size, (fig['width'], fig['height']))
        for yr, links in [('2001', {'02': '01', '05': '04', '06': '04', '09': '08'}),
                          ('2002', {'03': '02', '04': '02', '05': '02', '07': '06', '08': '06',
                                    '10': '09', '11': '09', '13': '12'})]:
            for old, new in links.items():
                self.assertEqual(ROWS[f'exam-{yr}-f-{old}']['quality']['overlap_hint'], f'010214-exam-{yr}-f-{new}')
                self.assertFalse(ROWS[f'exam-{yr}-f-{new}']['quality']['quarantined'])
        self.assertIn('2.05', ROWS['exam-2001-f-04']['solution']['md'])

    def test_fractional_delay_and_closed_loop_recurrences(self):
        self.assertIn('2.4Ts', ROWS['exam-2002-f-02']['stem']['md'])
        self.assertIn('e^{-0.2Ts}', ROWS['exam-2002-f-02']['stem']['md'])
        self.assertIn('e^{-0.8aT}', ROWS['exam-2002-f-02']['answer']['md'])
        self.assertIn('q^3[(1-d)+(d-b)q]', ROWS['exam-2002-f-02']['solution']['md'])
        a, alpha = math.exp(-.5 / 3.5), math.exp(-.25)
        b0, b1 = 1-math.exp(-.4 / 3.5), math.exp(-.4 / 3.5)-a
        c0, c1 = 1-math.exp(-.2), math.exp(-.2)-alpha
        B1 = 1+3*(1-alpha)+c1
        for exact in (True, False):
            v = [0.] * 90
            u = v.copy()
            e = v.copy()
            y = v.copy()
            for k in range(5, len(v)):
                y[k] = a*y[k-1]+b0*u[k-4]+b1*u[k-5]
                e[k] = 1-y[k]
                w = c0*(e[k]-a*e[k-1])+c1*(e[k-1]-a*e[k-2])
                v[k] = alpha*v[k-1]+c0*v[k-4]+c1*v[k-5]+w if exact else v[k-1]+w/B1
                u[k] = (v[k]-b1*u[k-1])/b0
            self.assertAlmostEqual(y[-1], 1., places=6)
            self.assertEqual(y[8], 0.)
            if exact:
                for k in range(9, len(y)):
                    self.assertAlmostEqual(y[k], 1-math.exp(-(.5*(k-5)-1.6)/2), places=10)

    def test_later_papers_pin_missing_diagram_and_distinct_dynamic_models(self):
        first = ROWS['exam-2003-f-07']
        self.assertTrue(first['quality']['quarantined'])
        self.assertFalse(first['stem']['figures'])
        self.assertEqual(ROWS['exam-2003-f-08']['quality']['overlap_hint'], '010214-exam-2003-f-07')
        self.assertIn('原图缺失', first['answer']['md'])
        self.assertIn('脉冲响应', ROWS['exam-2003-f-09']['stem']['md'])
        self.assertIn('阶跃响应', ROWS['exam-2003-f-09']['stem']['md'])
        self.assertIn('-0.08<K<0.52', ROWS['exam-2003-f-09']['answer']['md'])
        q = ROWS['exam-2007f-f-04']
        self.assertIn('-1.5', q['answer']['md'])
        self.assertTrue(q['source']['url'].endswith('#page=23'))
        f1, = ROWS['exam-2003-f-17']['stem']['figures']
        f2, = ROWS['exam-2007f-f-08']['stem']['figures']
        self.assertEqual(f1['sha256'], f2['sha256'])  # only the topology artwork is common
        self.assertIn('斜坡可达到', ROWS['exam-2003-f-17']['answer']['md'])
        self.assertIn('非恒定斜坡', ROWS['exam-2007f-f-08']['answer']['md'])
        for k in range(1, 15):
            s = lambda n: 2*(n-5+5*math.exp(-n/5))
            a = math.exp(-1/5)
            self.assertAlmostEqual(s(k)-s(k-1), 2*(1-5*(1-a)*a**(k-1)), places=12)

    def test_dahlin_discrete_two_real_plant_modes(self):
        q = ROWS['exam-2007f-f-06']
        self.assertIn('0.03980252', q['solution']['md'])
        a,b,h = math.exp(-1/5),math.exp(-.5),math.exp(-1)
        p,r = (5*(1-a)-2*(1-b))/3,(2*a*(1-b)-5*b*(1-a))/3
        self.assertAlmostEqual(p, .0398025180117859)
        self.assertAlmostEqual(r, .03152137298900834)
        us = [0.]*80; ys = us.copy(); es = us.copy(); vs = us.copy()
        for j in range(3,len(us)):
            ys[j]=(a+b)*ys[j-1]-a*b*ys[j-2]+p*us[j-2]+r*us[j-3]
            es[j]=1-ys[j]
            vs[j]=h*vs[j-1]+(1-h)*vs[j-2]+(1-h)*(es[j]-(a+b)*es[j-1]+a*b*es[j-2])
            us[j]=(vs[j]-r*us[j-1])/p
        self.assertEqual(ys[4],0)
        for j in range(5,len(ys)):
            self.assertAlmostEqual(ys[j],1-h**(j-4), places=10)

    def test_2008_and_2009_original_headers_and_noninteger_delays(self):
        row = ROWS['exam-2008f-f-04']
        self.assertIn('1.4Ts', row['stem']['md'])
        self.assertIn('0.6bT', row['solution']['md'])
        self.assertIn('第（4）问详下式', row['answer']['md'])
        self.assertIn('2008–2009学年第一学期', row['source']['ref'])
        self.assertIn('1.24>1', ROWS['exam-2008f-f-11']['answer']['md'])
        row = ROWS['exam-2009f-f-04']
        self.assertIn('0.6Ts', row['stem']['md'])
        self.assertIn('e^{-0.4T}', row['answer']['md'])
        self.assertIn('2009–2010学年第一学期', row['source']['ref'])
        a,b,h=math.exp(-.1),math.exp(-1/3),math.exp(-.25)
        m=(20*(1-a)-6*(1-b))/7
        n=(6*a*(1-b)-20*b*(1-a))/7
        self.assertAlmostEqual(m,.028919928960506467)
        self.assertAlmostEqual(n,.02503129582301538)
        self.assertAlmostEqual((m+n)/(1-a)/(1-b),2.)
        self.assertAlmostEqual((1-h)/m,7.64867858,places=5)
        for i,key in [(9,'solution'),(10,'stem'),(12,'solution'),(14,'stem')]:
            fig,=ROWS[f'exam-2009f-f-{i:02}'][key]['figures']
            path=COURSE/fig['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),fig['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(fig['width'],fig['height']))

    def test_2009_non_cancelling_controllers(self):
        from fractions import Fraction as F
        for r,s0,s1,y1,y2 in [
            (F(7,80),F(17,80),-F(81,800),-F(3,2),F(7,10)),
            (F(1449,2560),F(3159,2560),-F(16767,25600),0,0),
        ]:
            self.assertEqual(r-F(9,5)+s0,y1)
            self.assertEqual(F(81,100)-F(9,5)*r+s1+F(7,10)*s0,y2)
            self.assertEqual(F(81,100)*r+F(7,10)*s1,0)
            self.assertNotEqual(s0+s1*F(10,9),0)

    def test_2010_unsampled_feedforward_and_internal_poles(self):
        row=ROWS['exam-2010f-f-04']
        self.assertIn('通常不存在仅由输入样值确定',row['answer']['md'])
        T=1/4
        w=2*math.pi/T
        self.assertAlmostEqual(math.sin(w*T),0.)
        self.assertNotAlmostEqual(w*(math.exp(-T)-1)/(1+w*w),0.)
        row=ROWS['exam-2010f-f-11']
        self.assertIn('额外0',row['answer']['md'])
        self.assertIn('z=-1',row['solution']['md'])
        # A(1+r*q)+B(s0+s1*q) is the internal denominator, no unstable or boundary cancellation.
        r,s0,s1=.32,.76,-.64
        self.assertAlmostEqual(-2+r+.5*s0,-1.3)
        self.assertAlmostEqual(1-2*r+.5*(s0+s1),.42)
        self.assertAlmostEqual(r+.5*s1,0.)
        self.assertNotAlmostEqual(1-r,0.)

    def test_2011_extra_controller_equivalent_and_2012_missing_diagram(self):
        row=ROWS['exam-2011f-f-11']
        self.assertIn('s(s+3)',row['stem']['md'])
        self.assertIn('7(1-e^{-3T})',row['answer']['md'])
        row=ROWS['exam-2011f-f-05']
        fig,=row['solution']['figures']
        path=COURSE/fig['path']
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),fig['sha256'])
        with Image.open(path) as im:
            im.load()
            self.assertEqual(im.size,(fig['width'],fig['height']))
        self.assertIn('K(e^{-aT}-e^{-bT})q^3/[(b-a)',ROWS['exam-2012f-f-03']['solution']['md'])
        self.assertFalse(ROWS['exam-2012f-f-07']['quality']['quarantined'])
        self.assertIn('末端另叠加扰动',ROWS['exam-2012f-f-07']['stem']['md'])
        q6=ROWS['exam-2012f-f-restored-q06']
        self.assertTrue(q6['quality']['quarantined'])
        self.assertIsNone(q6['quality']['overlap_hint'])
        self.assertIn('图2主体被截',q6['quality']['quarantine_reason'])
        for i in (7,8,9):
            self.assertFalse(ROWS[f'exam-2012f-f-restored-q{i:02}']['quality']['quarantined'])

    def test_2013_impulse_invariance_and_answer_key_regressions(self):
        a=math.exp(-.1)
        b0,b1=10*a-9,10-11*a
        self.assertAlmostEqual(b0,.04837418035959473)
        self.assertAlmostEqual(-b1/b0,-.9672184883886076)
        self.assertIn('0.04837418',ROWS['exam-2013f-f-01']['answer']['md'])
        for suffix,key in [(2,'A'),(7,'ABC'),(8,'AD'),(10,'ABCD'),(11,'BD')]:
            self.assertEqual(ROWS[f'exam-2013f-f-{suffix:02}']['answer']['md'],key)
        z=complex(.5798619461409675, math.sqrt(1-.5798619461409675**2))
        A=(z-.74133)*z*(z*z-.608*z-.392)
        B=(.1493*z+.1095)*(1.51*z-1.119363)
        self.assertAlmostEqual((-A/B).real,3.3365456580979047)
        self.assertAlmostEqual((-A/B).imag,0)
        row=ROWS['exam-2013f-f-16']
        self.assertIn('3.336545658',row['answer']['md'])
        self.assertIn('Y_7=0.225443',row['solution']['md'])
        fig,=row['solution']['figures']
        f=COURSE/fig['path']
        self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(),fig['sha256'])

    def test_2014_separate_terms_and_correct_discrete_coefficients(self):
        row=ROWS['exam-2014f-f-01']
        self.assertIn('100s^2',row['answer']['md'])
        self.assertIn('0.144528374',row['answer']['md'])
        self.assertIn('覆盖',row['solution']['md'])
        a,b=11/200,math.sqrt(279)/200
        g=lambda t:30*(1-math.exp(-a*t)*(math.cos(b*t)+a/b*math.sin(b*t)))
        self.assertAlmostEqual(g(1),.14452837417215258)
        rho=math.exp(-a)
        step2=g(2)-(1+2*rho*math.cos(b))*g(1)
        self.assertAlmostEqual(step2,.13932373375046)
        old=ROWS['exam-2014f-f-05']
        self.assertTrue(old['source']['term'].endswith('-1'))
        self.assertIn('P/(1+A+B)',old['answer']['md'])
        q=ROWS['exam-2014f-f2-restored-q02']
        self.assertTrue(q['source']['term'].endswith('-2'))
        self.assertFalse(q['quality']['quarantined'])
        self.assertIn('0.9',q['solution']['md'])
        self.assertIn('0.904837',ROWS['exam-2014f-f-07']['solution']['md'])
        self.assertIn('0.44431984',ROWS['exam-2014f-f2-05']['answer']['md'])

    def test_dahlin_2015_sampled_delay_and_controller_response(self):
        q=ROWS['exam-2015f-f-11']
        self.assertTrue(q['source']['url'].endswith('#page=80'))
        self.assertIn('0.028919928961',q['answer']['md'])
        self.assertIn('0.025031295823',q['answer']['md'])
        self.assertIn('1.01694628',ROWS['exam-2015f-f-05']['answer']['md'])
        fig, = q['solution']['figures']
        path=COURSE / fig['path']
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),fig['sha256'])
        with Image.open(path) as im:
            im.load()
            self.assertEqual(im.size,(fig['width'],fig['height']))
        a,b,r=math.exp(-1/3),math.exp(-1/10),math.exp(-1/4)
        step=lambda t: 2*(1+(3*math.exp(-t/3)-10*math.exp(-t/10))/7)
        B0,B1=step(1),step(2)-(1+a+b)*step(1)
        kmax=48
        u,y=[0.]*kmax,[0.]*kmax
        for k in range(kmax):
            up=lambda j: u[j] if j>=0 else 0.0
            yp=lambda j: y[j] if j>=0 else 0.0
            x=(1-r)*(1-(a+b)*(k>=1)+a*b*(k>=2))
            u[k]=(x+(r*B0-B1)*up(k-1)+r*B1*up(k-2))/B0
            y[k]=(a+b)*yp(k-1)-a*b*yp(k-2)+B0*up(k-3)+B1*up(k-4)
            expected=0.0 if k<3 else 1-r**(k-2)
            self.assertAlmostEqual(y[k],expected,places=10)
        self.assertLess(u[1],0)

    def test_cohort_2014_composite_loop_topology_and_two_zero_treatments(self):
        from fractions import Fraction as F
        q=ROWS['exam-2015f-f2-08']
        self.assertIsNone(q['source']['year'])
        self.assertIn('0.2(z+0.9)',q['stem']['md'])
        self.assertIn('20B/(19A_d)',q['solution']['md'])
        self.assertIn(r'\delta(t-5T)',ROWS['exam-2015f-f2-02']['stem']['md'])
        for z in (F(-9,10),F(0),F(1,5),F(1,2),F(1),F(2)):
            A=(z-1)*(z-F(3,5)); B=(z+F(9,10))/5
            Ad=(z-F(1,5))*(z-F(1,2))
            self.assertEqual(A+F(9,10)*z-F(1,2),Ad)
            self.assertEqual(A*(z+F(393,950))+B*(231*z-131)/95,z*Ad)
        for core in ('01','08'):
            f,=ROWS['exam-2015f-f2-'+core]['stem']['figures']
            path=COURSE / f['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))

    def test_longer_public_scan_recovers_feedback_and_program_not_bode(self):
        missing=ROWS['exam-2015-f-01']
        self.assertTrue(missing['quality']['quarantined'])
        self.assertFalse(missing['stem']['figures'])
        self.assertEqual(ROWS['exam-2015-f-02']['quality']['overlap_hint'],'010214-exam-2015-f-01')
        for suffix,part in [('06','stem'),('08','solution'),('09','stem')]:
            item=ROWS['exam-2015-f-'+suffix]
            self.assertFalse(item['quality']['quarantined'])
            f,=item[part]['figures']
            path=COURSE/f['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))
        self.assertTrue(ROWS['exam-2015-f-08']['source']['url'].endswith('#page=89'))
        self.assertIn('0.3945q^4-0.0032q^5-0.2145q^6',ROWS['exam-2015-f-08']['answer']['md'])
        self.assertIn('0.7092',ROWS['exam-2015-f-08']['solution']['md'])
        self.assertIn('5.800646986',ROWS['exam-2015-f-06']['answer']['md'])
        self.assertFalse(ROWS['exam-2015-f-restored-q07']['quality']['quarantined'])
        y,u,e=[0.]*101,[0.]*101,[0.]*101
        for i in range(6,101):
            y[i]=.75*y[i-1]+.15*u[i-4]+.11*u[i-5]
            e[i]=1-y[i]
            u[i]=2.63*e[i]-1.95*e[i-1]-.13*u[i-1]+.84*u[i-2]
        self.assertEqual(y[9],0)
        self.assertAlmostEqual(y[10],.3945)
        self.assertAlmostEqual(u[8],2.845247)
        self.assertAlmostEqual(y[100],.7092463015065551)

    def test_fractional_delay_and_exact_2016_deadbeat_plants(self):
        delayed=ROWS['exam-2016-f-01']
        self.assertIn('e^{-2.3s}',delayed['stem']['md'])
        self.assertIn('0.7/6',delayed['answer']['md'])
        q=ROWS['exam-2016-f-09']
        self.assertIn('bq^2/(1-aq)',q['answer']['md'])
        self.assertIn('q^2(3-2q)',q['answer']['md'])
        self.assertTrue(q['source']['url'].endswith('#page=94'))
        f,=q['stem']['figures'];path=COURSE/f['path']
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
        with Image.open(path) as im:
            im.load()
            self.assertEqual(im.size,(f['width'],f['height']))
        for other in ('10','11'):
            self.assertEqual(ROWS['exam-2016-f-'+other]['quality']['overlap_hint'], '010214-exam-2016-f-09')
        a=math.exp(-.2); b=2.5*(1-a)
        u=[1/b]+[.4]*15;y=[0.]*16
        for k in range(2,len(y)):
            y[k]=a*y[k-1]+b*u[k-2]
        self.assertAlmostEqual(y[2],1)
        self.assertTrue(all(abs(v-1)<1e-12 for v in y[2:]))
        step=lambda k:max(0,.1*k)
        for k in range(3,16):
            self.assertAlmostEqual(3*step(k-2)-2*step(k-3),.1*k)

    def test_2017_cohort_date_adc_and_nonsettling_response(self):
        from fractions import Fraction as F
        i = ROWS['exam-2017-f-01']
        self.assertEqual(i['source']['year'],2020)
        self.assertIn('2020-2021-1',i['source']['term'])
        self.assertIn('2785',i['answer']['md'])
        self.assertEqual(round(819+.6*(4095-819)),2785)
        f,=i['stem']['figures']
        path=COURSE/f['path']
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
        with Image.open(path) as im:
            im.load()
            self.assertEqual(im.size,(f['width'],f['height']))
        a,c=[F(1,2),F(2,5),F(3,10)],[F(3,5),F(7,10),F(4,5)]
        G=lambda z: sum(ck/(z-ak) for ck,ak in zip(c,a))
        self.assertEqual(-1/G(1),-F(210,737))
        self.assertEqual(-1/G(-1),F(130,197))
        self.assertLess(1+G(-1),0)
        self.assertGreater(1+G(-2),0)
        q=ROWS['exam-2017-f-05']
        self.assertIn('没有有限2%调节时间',q['answer']['md'])
        self.assertIn('-210/737<K<130/197',q['answer']['md'])
        r=ROWS['exam-2017-f-10']
        self.assertFalse(r['quality']['quarantined'])
        self.assertIn('controleng.com/top-10-tuning-tips-for-control-engineers/',r['stem']['md'])
        self.assertIn('中文中段不全',r['stem']['md'])

    def test_2018_cohort_piecewise_input_and_pid_question_figure(self):
        q=ROWS['exam-2018-f-restored-q03']
        self.assertEqual(q['source']['year'],2021)
        self.assertIn('u[1]=u[2]=2',q['stem']['md'])
        h=lambda k: (0 if k<0 else 2 if k==0 else .5**(k-1)+.4**(k-1))
        u=[0,2,2,1,1]+[0]*10
        y=[0.]*len(u)
        for k in range(len(u)):
            P=lambda s,j:s[j] if j>=0 else 0.
            y[k]=.9*P(y,k-1)-.2*P(y,k-2)+2*u[k]+.2*P(u,k-1)-.5*P(u,k-2)
            self.assertAlmostEqual(y[k],2*h(k-1)+2*h(k-2)+h(k-3)+h(k-4))
        sim=ROWS['exam-2018-f-10']
        self.assertIn('不能断言某Simulink块实例一定设置为 Mux',sim['solution']['md'])
        files=[]
        for k in ('stem','solution'):
            f,=sim[k]['figures'];path=COURSE/f['path'];files.append(path)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),f['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))
        self.assertNotEqual(*files)
        target=ROWS['exam-2018-f-13']
        self.assertIn('7.13831357',target['answer']['md'])
        self.assertIn('额外的极点在 $z=0$',target['answer']['md'])
        self.assertEqual(ROWS['exam-2018-f-08']['source']['year'],2021)
        self.assertIn('仍稳定',ROWS['exam-2018-f-08']['answer']['md'])

    def test_2019_cohort_prefers_source_polynomial_and_paper_pid_wording(self):
        q=ROWS['exam-2019-f-05']
        self.assertIn('2z^2-3z+1',q['stem']['md'])
        self.assertIn('8z^3+4z^2+2z+4',q['answer']['md'])
        self.assertIn('48z^2+24z+0',q['solution']['md'])
        poly=lambda z: 8*z**3+4*z**2+2*z+4
        inv=lambda z: 4*z**3+2*z**2+4*z+8
        for z in [0, .5, -.5, 1j, .1+.2j]:
            self.assertAlmostEqual(8*poly(z)-4*inv(z), z*(48*z**2+24*z))
        pid=ROWS['exam-2019-f-06']
        self.assertIn('理想连续PID的传递函数',pid['stem']['md'])
        self.assertIn('纸面',q['solution']['md'])
        self.assertEqual(ROWS['exam-2019-f-07']['quality']['overlap_hint'],'010214-exam-2019-f-06')
        for s in ('restored-q04','restored-q07'):
            self.assertFalse(ROWS['exam-2019-f-'+s]['quality']['quarantined'])
        original,=ROWS['exam-2015-f-06']['stem']['figures']
        restored,=ROWS['exam-2019-f-restored-q04']['stem']['figures']
        self.assertEqual(original['sha256'],restored['sha256'])

    def test_2022_analytic_gain_and_original_deadbeat_numerator(self):
        p = ROWS['exam-2022f-f-03']
        self.assertIn('-4/3<K<0',p['answer']['md'])
        self.assertIn('-0.86513482',p['answer']['md'])
        r = ROWS['exam-2022f-f-11']
        self.assertIn('3e^{-0.1s}',r['stem']['md'])
        self.assertIn('b=3(1-a)',r['answer']['md'])
        self.assertEqual(ROWS['exam-2022f-f-12']['quality']['overlap_hint'],'010214-exam-2022f-f-11')
        poles=[1,math.exp(-1/12),math.exp(-1/20)]
        v=[-.5,-4.5*(1-poles[1]),17.5*(1-poles[2])]
        self.assertAlmostEqual(sum(v),-.006315062930538851,places=12)
        def coeff(k):
            return (7.492894316-.00012969146*k,.499306724+.023569895*k,.007798960-.021490463*k,-.001949740*k)
        for k,want in [(-1,False),(-.8,True),(.01,False)]:
            a,b,c,d=coeff(k)
            self.assertEqual(min(a,b,c,d)>0 and b*c>a*d,want)
        edge=-.865134822184334
        a,b,c,d=coeff(edge)
        self.assertAlmostEqual(b*c,a*d,places=7)
        self.assertEqual(len(ROWS['exam-2022f-f-09']['stem']['figures']),2)

    def test_2021_cohort_source_polynomials_and_disturbance_topology(self):
        stability=ROWS['exam-2023f-f-02']
        self.assertIn('8z^4+4z^3+7z-1',stability['stem']['md'])
        self.assertIn('48z^2+24z',stability['solution']['md'])
        control=ROWS['exam-2023f-f-03']
        self.assertIn('s(9s+1)',control['stem']['md'])
        self.assertIn('9.14862663',control['answer']['md'])
        r = ROWS['exam-2023f-f-restored-q03']
        self.assertFalse(r['quality']['quarantined'])
        self.assertIn('0.42',r['stem']['md'])
        cascade=ROWS['exam-2023f-f-04']
        fig,=cascade['stem']['figures']
        file=COURSE/fig['path']
        self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(),fig['sha256'])
        self.assertIn('D₂进入燃气供应子系统、D₁进入加热炉',fig['alt'])
        with Image.open(file) as im:
            im.load()
            self.assertEqual(im.size,(fig['width'],fig['height']))
        for i in ('05','06','07'):
            self.assertEqual(ROWS['exam-2023f-f-'+i]['quality']['overlap_hint'],'010214-exam-2023f-f-04')

    def test_latest_cohort_preserves_proof_and_three_part_design(self):
        r = ROWS['exam-2024f-f-restored-q02']
        self.assertFalse(r['quality']['quarantined'])
        self.assertIn('2022级', r['source']['ref'])
        self.assertIsNone(r['source']['year'])
        self.assertIn('#page=123', r['source']['url'])
        self.assertIn('m=k+j', r['solution']['md'])
        for x, y in [('10', '09'), ('11', '09'), ('13', '12'), ('14', '12')]:
            self.assertEqual(ROWS[f'exam-2024f-f-{x}']['quality']['overlap_hint'],
                             f'010214-exam-2024f-f-{y}')
        dynam = ROWS['exam-2024f-f-12']
        problem = ROWS['exam-2024f-f-16']
        self.assertIn('MATLAB', problem['stem']['md'])
        self.assertIn('tiledlayout(2,2)', problem['solution']['md'])
        self.assertIn('前五个样本为 $0,0.9,1.35,1.521,1.5255$',dynam['solution']['md'])
        for q in (dynam, problem):
            desc, = q['solution']['figures']
            fn = COURSE / desc['path']
            self.assertEqual(hashlib.sha256(fn.read_bytes()).hexdigest(), desc['sha256'])
            with Image.open(fn) as im:
                im.load()
                self.assertEqual(im.size, (desc['width'], desc['height']))
        a, b, c = (math.exp(-1 / t) for t in (3, 10, 4))
        s1, s2 = [2*(1+(3*a**k-10*b**k)/7) for k in (1, 2)]
        b1, b2 = s1, s2-(1+a+b)*s1
        u = []
        for k in range(16):
            base = (1-c) * (1-(a+b)*(k>=1)+(a*b)*(k>=2))
            u.append((base - (b2-b1*c)*(u[k-1] if k >= 1 else 0)
                      + b2*c*(u[k-2] if k >= 2 else 0)) / b1)
        self.assertAlmostEqual(u[0], 7.64867774, places=7)
        self.assertAlmostEqual(u[1], -5.41607375, places=7)
        self.assertAlmostEqual(u[2], 5.83193576, places=7)
        for k in range(4, 16):
            def y(i): return 1-c**(i-2) if i >= 3 else 0
            self.assertAlmostEqual(y(k)-(a+b)*y(k-1)+a*b*y(k-2),
                                   b1*u[k-3]+b2*u[k-4], places=12)

    def test_textbook_sampling_and_stable_cancellation_against_companion(self):
        keep = {1, 5, 6, 7, 8, 10, 16, 21, 25, 30, 32}
        for k in range(1,34):
            row = ROWS[f'tb-{k:02}']
            self.assertIn('李嗣福第二版',row['source']['ref'])
            self.assertIn('PDF',row['source']['ref'])
            self.assertIn('#page=',row['source']['url'])
            self.assertEqual(row['quality']['quarantined'], k not in keep)
            if k not in keep:
                dst = row['quality']['overlap_hint']
                self.assertIn(int(dst[-2:]),keep)
        self.assertIn(r'\tau^{-1}',ROWS['tb-01']['stem']['md'])
        self.assertIn('\\omega_2+\\omega_m',ROWS['tb-05']['answer']['md'])
        self.assertIn('(4) 初1、终0',ROWS['tb-21']['answer']['md'])
        for q in (0,0.2,0.3,0.62,0.79):
            self.assertAlmostEqual(1/(1-2*q)-1.5*q/(1-2.5*q+q*q),1/(1-.5*q))
        self.assertIn('-3-2k',ROWS['tb-25']['answer']['md'])
        self.assertIn('-e^{-0.4T}',ROWS['tb-32']['answer']['md'])
        self.assertIn('+2e^{-0.8T}',ROWS['tb-32']['answer']['md'])
        for i in (1,5):
            row = ROWS[f'tb-{i:02}']
            d, = row['stem']['figures']
            im_path = COURSE/d['path']
            self.assertEqual(d['sha256'],hashlib.sha256(im_path.read_bytes()).hexdigest())
            with Image.open(im_path) as im:
                im.load()
                self.assertEqual(im.size,(d['width'],d['height']))

    def test_textbook_state_models_and_real_sampling_locations(self):
        self.assertIn("r[k]+0.1r[k-1]",ROWS['tb-34']['stem']['md'])
        self.assertIn("0,1.1,0.11,0.781",ROWS['tb-34']['solution']['md'])
        self.assertIn("(-7,9,-23,16)",ROWS['tb-36']['solution']['md'])
        self.assertIn("1/[z(z+3)]",ROWS['tb-38']['answer']['md'])
        self.assertIn("e^{-Ts}/[(s+1)(s+2)]",ROWS['tb-42']['stem']['md'])
        self.assertIn("(1-a)^2/2",ROWS['tb-42']['solution']['md'])
        self.assertIn("G_d(z)=(a-b)(z-1)",ROWS['tb-44']['answer']['md'])
        self.assertIn("Y=P[D_1(R-Y)+D_2R]",ROWS['tb-88']['solution']['md'])
        self.assertIn("V=D(R-Y)-LV",ROWS['tb-88']['solution']['md'])
        modes = (math.exp(-.3),math.exp(-.6))
        a,b = modes
        x1,x2 = 0,0
        for k in range(1,10):
            x1,x2 = (2*a-b)*x1+(a-b)*x2+.5-a+b/2, (-2*a+2*b)*x1+(-a+2*b)*x2+a-b
            self.assertAlmostEqual(x2,a**k-b**k,places=11)
        for key,part in ((36,'solution'),(42,'stem'),(87,'stem'),(88,'stem')):
            q=ROWS[f'tb-{key:02}']
            f,=q[part]['figures']
            path=COURSE/f['path']
            self.assertEqual(f['sha256'],hashlib.sha256(path.read_bytes()).hexdigest())
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))

    def test_textbook_stability_fractional_delay_and_multirate_models(self):
        for x,n in [(55,54),(58,57),(59,57),(61,60)]:
            self.assertEqual(ROWS[f'tb-{x}']['quality']['overlap_hint'],f'010214-tb-{n}')
            self.assertFalse(ROWS[f'tb-{n}']['quality']['quarantined'])
        ste=ROWS['tb-54']
        self.assertIn("1.5-0.5z^{-1}",ste['stem']['md'])
        self.assertIn("1+2t",ste['stem']['md'])
        self.assertIn("误差趋0.2",ste['answer']['md'])
        d=ROWS['tb-57']
        self.assertIn("1/(z-1)",d['stem']['md'])
        self.assertIn("2.4Ts",d['stem']['md'])
        self.assertIn("1.30874",d['solution']['md'])
        self.assertIn("1.09961",d['solution']['md'])
        r=ROWS['tb-60']
        self.assertIn("未标周期",r['stem']['md'])
        for a,b,second_gain,n in ((math.exp(-.1),1.,.5,.95241871),
                                  (1.,math.exp(-.1),(1-math.exp(-.1))/.2,.90634623)):
            self.assertAlmostEqual(second_gain*(a+b),n,places=7)
            y,xx=0,0
            Y=[0]
            for _ in range(5):
                xx+=1-y
                y,xx=b**2*y+second_gain*(a+b)*xx,a*a*xx
                Y.append(y)
            c=second_gain*(a+b); y1,y2=0,0
            for k in range(1,6):
                now=(a*a+b*b-c)*y1-(a*b)**2*y2+c
                self.assertAlmostEqual(now,Y[k],places=11)
                y1,y2=now,y1
        for k in (45,54,57,60):
            f,=ROWS[f'tb-{k}']['stem']['figures']
            path=COURSE/f['path']
            self.assertEqual(f['sha256'],hashlib.sha256(path.read_bytes()).hexdigest())
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(f['width'],f['height']))

    def test_textbook_design_exactness_and_ordinary_table_limitation(self):
        self.assertIn("(0.2s+1)/(s+1)",ROWS['tb-62']['stem']['md'])
        self.assertIn("T(1-e^{-2T})",ROWS['tb-65']['answer']['md'])
        self.assertIn("不能把两个发散",ROWS['tb-65']['solution']['md'])
        for k in (70,72):
            fig,=ROWS[f'tb-{k}']['solution']['figures']
            path=COURSE/fig['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),fig['sha256'])
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size,(fig['width'],fig['height']))
        self.assertTrue(ROWS['tb-70']['quality']['quarantined'])
        self.assertFalse(ROWS['tb-72']['quality']['quarantined'])
        for z in (.24,.95,1.7,2.1):
            A=(z-1)**2
            B=(z+1)/2
            self.assertAlmostEqual(A*(z+11/25)+B*(28*z-22)/25,z*(z-.4)*(z-.6),places=12)
            self.assertAlmostEqual(A*(z+.75)+B*(10*z-6)/4,z**3,places=12)
            A=(z-1)*(z-.7)
            B=.1*(z+.85)
            self.assertAlmostEqual(A*(z+493/1147)+B*(6540*z-4060)/1147,z*(z-.2)*(z-.5),places=12)
        self.assertEqual(ROWS['tb-80']['quality']['overlap_hint'],'010214-tb-79')
