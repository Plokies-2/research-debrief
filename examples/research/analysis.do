clear all
set more off
set seed 25122026
set obs 120
gen course_id = _n
gen region = ceil(course_id / 10)
gen double assign_rank = runiform()
bysort region (assign_rank): gen byte treatment_sms = _n <= 5
gen double course_shock = rnormal(0,.35)
expand 20
bysort course_id: gen student_no = _n
gen byte baseline_employed = runiform() < .50
gen double age = round(20 + 25*runiform())
gen byte previous_enrollee = runiform()<.38
gen double prob = invlogit(-.35 + .20*treatment_sms + .20*baseline_employed + .37*treatment_sms*baseline_employed + .018*(age-32) + .16*previous_enrollee + course_shock + .025*(region-6.5))
gen byte first_class_attended = runiform()<prob
drop prob course_shock assign_rank
sort course_id student_no
save "synthetic.dta", replace
export delimited using "synthetic.csv", replace
tempname h
postfile `h' str12 block str12 run_id str40 term double estimate se p_value n df control_mean using "results_tmp.dta", replace
quietly summarize first_class_attended if treatment_sms==0
local control = r(mean)
foreach spec in 1 2 3 {
    if `spec' == 1 regress first_class_attended treatment_sms, vce(cluster course_id)
    if `spec' == 2 regress first_class_attended treatment_sms i.region, vce(cluster course_id)
    if `spec' == 3 regress first_class_attended treatment_sms i.region age baseline_employed previous_enrollee, vce(cluster course_id)
    local n = e(N)
    local df = e(df_r)
    lincom treatment_sms
    post `h' ("main") ("v3_s`spec'") ("treatment_sms") (r(estimate)) (r(se)) (r(p)) (`n') (`df') (`control')
}
regress first_class_attended i.treatment_sms##i.baseline_employed i.region age previous_enrollee, vce(cluster course_id)
local n = e(N)
local df = e(df_r)
quietly lincom 1.treatment_sms
post `h' ("hetero") ("v3_h0") ("not_employed") (r(estimate)) (r(se)) (r(p)) (`n') (`df') (`control')
quietly lincom 1.treatment_sms+1.treatment_sms#1.baseline_employed
post `h' ("hetero") ("v3_h1") ("employed") (r(estimate)) (r(se)) (r(p)) (`n') (`df') (`control')
quietly lincom 1.treatment_sms#1.baseline_employed
post `h' ("hetero") ("v3_diff") ("difference") (r(estimate)) (r(se)) (r(p)) (`n') (`df') (`control')
regress first_class_attended treatment_sms i.region age baseline_employed previous_enrollee if previous_enrollee==0, vce(cluster course_id)
local n = e(N)
local df = e(df_r)
quietly summarize first_class_attended if e(sample)&treatment_sms==0
local ctrl_sub = r(mean)
quietly lincom treatment_sms
post `h' ("robust") ("v4_noprev") ("treatment_sms") (r(estimate)) (r(se)) (r(p)) (`n') (`df') (`ctrl_sub')
postclose `h'
use "results_tmp.dta", clear
format estimate se p_value control_mean %21.15g
export delimited using "results.csv", replace
display "SLIDES_FIXTURE_COMPLETE"
