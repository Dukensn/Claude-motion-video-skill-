import { VERSION } from '../version'
import { CAMERAS as ECO } from './schoolPlan'
import { CAMERAS as COMPLETE } from '../versions/complete/data/schoolPlan'

export const CAMERAS = VERSION === 'complete' ? COMPLETE : ECO
