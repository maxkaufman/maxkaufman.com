// Lifting data from Hevy (pulled Dec 12, 2026). Upper body only, by choice.
// Dumbbell weights are per dumbbell (Hevy logs the pair combined, so these are halved).
window.LIFTS = {
  updated: '2026-12-12', since: '2022-08', workouts: 300,
  bench: { pr: 305, prDate: '2026-06-23', sessions: 136,
    // estimated 1-rep max from the best set each month (lb)
    monthly: [['2022-08',153],['2024-01',247],['2024-12',270],['2025-01',274],['2025-02',282],['2025-03',282],['2025-04',294],['2025-05',286],
      ['2025-06',266],['2025-07',282],['2025-08',282],['2025-09',282],['2025-10',298],['2025-11',298],['2025-12',306],['2026-01',306],['2026-02',306],
      ['2026-03',298],['2026-04',302],['2026-05',309],['2026-06',309],['2026-07',302],['2026-08',286],['2026-09',294],['2026-10',294],['2026-11',306],['2026-12',298]],
    milestones: [['2022-08','135'],['2024-01','225'],['2025-04','285'],['2026-06','305']] },
  barbell: [
    { name: 'Bench press', w: 305, reps: 1, date: '2026-06-23' },
    { name: 'Incline bench press', w: 155, reps: 8, date: '2025-10-07' },
    { name: 'Pull-ups', bw: true, reps: 14, date: '2026-11-29' },
  ],
  dumbbell: [
    { name: 'Bench press', w: 90, reps: 7, date: '2025-10-01' },
    { name: 'Incline press', w: 70, reps: 9, date: '2024-01-25' },
    { name: 'Biceps curl', w: 55, reps: 9, date: '2025-12-29' },
    { name: 'Hammer curl', w: 45, reps: 7, date: '2024-01-10' },
    { name: 'Shrug', w: 65, reps: 12, date: '2026-11-14' },
    { name: 'Lateral raise', w: 25, reps: 7, date: '2026-06-12' },
  ],
};
