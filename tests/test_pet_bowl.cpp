// Runs on a computer: tests/run.sh
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
#include "../firmware/pet_bowl/config.h"
#include "../firmware/pet_bowl/container_math.h"

static int failures = 0;
#define CHECK(x) do { if (!(x)) { std::printf("FAILED line %d: %s\n", __LINE__, #x); failures++; } } while (0)
static bool near(float a, float b, float by) { return std::fabs(a - b) <= by; }

static int32_t setting(uint8_t code) {
  for (const sensorlink::Item& i : PRODUCT_SETTINGS) if (i.code == code) return i.value;
  return -1;
}
static container::Limits bowl() {
  container::Limits l;
  l.emptyGrams = setting(sensorlink::kEmptyContainerG);
  l.fullGrams = setting(sensorlink::kFullContainerG);
  l.refillGrams = setting(sensorlink::kRefillG);
  l.bigStep = BIG_STEP_G;
  l.refillMargin = REFILL_MARGIN_G;
  return l;
}

static void testScale() {
  // From a cell with 1 mV/V to one with 2 mV/V, also with the signal wires swapped
  for (float perGram : {215.0f, 430.0f, -300.0f}) {
    container::Scale s;
    CHECK(!s.calibrate(300000, 1400, LEAST_CALIBRATION_G));  // no zero yet
    s.zero = 80000;
    s.hasZero = true;
    const int32_t full = 80000 + static_cast<int32_t>(1400 * perGram);
    CHECK(!s.isLoaded(80000 + static_cast<int32_t>(20 * perGram), LEAST_CALIBRATION_G));
    CHECK(s.calibrate(full, 1400, LEAST_CALIBRATION_G));
    CHECK(near(s.grams(full), 1400, 0.5f));
    const int32_t half = 80000 + static_cast<int32_t>(900 * perGram);
    CHECK(!s.calibrate(half, 1400, LEAST_CALIBRATION_G));    // a half-empty bowl is not taken for a full one
    CHECK(near(s.grams(half), 900, 0.5f));
    CHECK(!s.isLoaded(full, MOST_WEIGHT_G));
    CHECK(s.isLoaded(80000 + static_cast<int32_t>(20000 * perGram), MOST_WEIGHT_G));  // a paw
    // The heaviest thing that is weighed stays inside the converter's range
    CHECK(std::fabs(80000 + MOST_WEIGHT_G * perGram) < container::kHighestCount);
  }
}

// Two months of a pet that eats perMeal grams in a few visits. The bowl is filled up each morning.
static void testMonths(float perVisit) {
  container::Usage u;
  const container::Limits l = bowl();
  float food = 1000;
  bool saving = false;
  int wrong = 0, warnings = 0, late = 0;
  for (int half = 0; half < 60 * 48; half++) {
    const int hour = half % 48 / 2;
    if (half % 48 == 14) food = 1000 - std::rand() % 60;
    if (half % 2 == 0 && (hour == 8 || hour == 11 || hour == 14 || hour == 18 || hour == 21)) food = food > perVisit ? food - perVisit : 0;
    const float drift = 4 * std::sin(half * 0.13f);
    container::Reading r = u.update(400 + food + drift + std::rand() % 5 - 2, 1800, l, saving);
    if (u.maybe) r = u.update(400 + food + drift + std::rand() % 5 - 2, 120, l, saving);
    CHECK(r.present && !u.maybe);
    CHECK(near(r.leftGrams, food, 8));
    if (r.refill && food > 240) wrong++;
    if (!r.refill && food < 190) late++;
    if (r.refill) warnings++;
  }
  std::printf("  %.0f g a visit: %d half hours with a warning, %d wrong, %d late\n", perVisit, warnings, wrong, late);
  CHECK(wrong == 0 && late == 0);
  CHECK((warnings > 0) == (perVisit * 5 > 800));
}

static void testOddThings() {
  container::Usage u;
  const container::Limits l = bowl();
  bool saving = false;
  container::Reading r = u.update(1400, 0, l, saving);
  CHECK(r.present && !r.refill && near(r.percent, 100, 0.1f));
  // A muzzle lifts or presses the bowl for one look: no warning.
  r = u.update(450, 1800, l, saving);
  CHECK(!r.refill && u.maybe);
  r = u.update(1300, 120, l, saving);
  CHECK(!r.refill && near(r.leftGrams, 900, 1));
  // The bowl is away for washing: nothing is said about it.
  r = u.update(3, 1800, l, saving);
  CHECK(!r.present);
  // Empty
  u.update(402, 1800, l, saving);
  r = u.update(401, 120, l, saving);
  CHECK(r.present && r.refill && r.leftGrams < 3);
  // Filled
  u.update(1390, 1800, l, saving);
  r = u.update(1391, 120, l, saving);
  CHECK(!r.refill && near(r.percent, 99, 0.5f));
}

int main() {
  testScale();
  testMonths(60);
  testMonths(180);
  testMonths(300);
  testOddThings();
  std::printf(failures ? "%d checks failed\n" : "Pet bowl arithmetic: all checks passed\n", failures);
  return failures ? EXIT_FAILURE : EXIT_SUCCESS;
}
